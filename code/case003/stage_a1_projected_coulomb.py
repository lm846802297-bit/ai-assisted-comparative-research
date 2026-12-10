#!/usr/bin/env python3
"""Stage A1: project the planar gate-screened Coulomb kernel onto a 2D QW.

This computes only the electrostatic matrix V_(nm),(n'm')(q). It does not
compute a second-Born self-energy, polarization, linewidth, or absorption.
"""
import json, hashlib, platform, subprocess
from pathlib import Path
import numpy as np
from scipy.constants import hbar, electron_mass, Boltzmann
from numpy.polynomial.legendre import leggauss
from scipy.constants import elementary_charge, epsilon_0, pi, electron_volt

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
INPUT=ROOT/'data'/'stage_A1_gate_projection_input.json'
OUTPUT=ROOT/'data'/'stage_A1_gate_projection_output.json'
P=json.loads(INPUT.read_text())
EPS=float(P['material']['epsilon_r_semiconductor'])
L=float(P['quantum_well']['width_nm'])
DEPTH=float(P['quantum_well']['top_edge_depth_below_semiconductor_interface_nm'])
SUBBANDS=P['quantum_well']['subbands']
STACKS={k:[tuple(map(float,x)) for x in v] for k,v in P['gate_stacks'].items()}
QS=list(map(float,P['fourier_wave_numbers_nm-1']))
CHANNELS=[(0,0),(1,1),(0,1)]
ORDERS=list(map(int,P['quadrature']['convergence_orders']))
NPROD=int(P['quadrature']['production_order'])
E2_4PI=elementary_charge**2/(4*pi*epsilon_0)/electron_volt*1e9

def dtn_y(layers,q):
    if q==0.0:
        return 1.0/sum(t/eps for t,eps in layers)
    t,eps=layers[-1]
    y=eps*q/np.tanh(q*t)
    for t,eps in reversed(layers[:-1]):
        z=eps*q
        th=np.tanh(q*t)
        y=(y+z*th)/(1.0+(y/z)*th)
    return y

def reflection(layers,q):
    if q==0.0:
        return -1.0
    y=dtn_y(layers,q)
    return (EPS*q-y)/(EPS*q+y)

def project(q,layers,nz):
    x,w=leggauss(nz)
    ztop=-DEPTH
    z=0.5*L*(x+1.0)+(ztop-L)
    wz=0.5*L*w
    xloc=z-(ztop-L)
    phi=np.array([np.sqrt(2.0/L)*np.sin(n*pi*xloc/L) for n in SUBBANDS])
    rho=np.array([np.conjugate(phi[n])*phi[m] for n,m in CHANNELS])
    kernel=np.exp(-q*np.abs(z[:,None]-z[None,:]))
    kernel+=reflection(layers,q)*np.exp(q*(z[:,None]+z[None,:]))
    weighted=rho*wz[None,:]
    integ=weighted.conj()@kernel@weighted.T
    pref=2*pi*E2_4PI/(EPS*q)
    return pref*integ

# Production matrices at the highest specified quadrature order.
density_cm2=float(P['electronic_state_for_next_stage']['sheet_density_cm-2'])
density_nm2=density_cm2*1e-14
kF=(2*pi*density_nm2)**0.5
EF=pi*(hbar**2/(float(P['material']['m_effective_over_me_by_subband'][0])*electron_mass))*density_cm2*1e4/electron_volt
kBT=Boltzmann*float(P['electronic_state_for_next_stage']['temperature_K'])/electron_volt
eot_A=sum(t*3.9/eps for t,eps in STACKS['A'])
eot_B=sum(t*3.9/eps for t,eps in STACKS['B'])
result={'input':P,'model_notes':{
  'geometry':'semiconductor half-space z<0 with planar multilayer gate stack at z>0',
  'well':'infinite square well occupying [-depth-width,-depth] nm',
  'pair_basis':'independent real density channels 11, 22, 12; channel 21 is the Hermitian conjugate of 12',
  'interaction_formula':'V_ab(q)=e^2 integral dz dz prime rho_a*(z) G_q(z,z prime) rho_b(z prime)',
  'G_q':'[exp(-q|z-z prime|)+r(q) exp(q(z+z prime))]/[2 eps0 eps_r q]',
  'scope':'electrostatic projection only; no second-Born scattering calculation',
  'derived_electronic_scales_for_next_stage':{'kF_nm_inv':kF,'two_kF_nm_inv':2*kF,'EF_meV_using_ground_subband_mass':1000*EF,'kBT_meV':1000*kBT},
  'EOT_A_nm':eot_A,'EOT_B_nm':eot_B,'EOT_difference_nm':eot_A-eot_B
},'data':{},'convergence':{}}
for q in QS:
    result['data'][str(q)]={}
    for name,layers in STACKS.items():
        V=project(q,layers,NPROD)
        ev=np.linalg.eigvalsh(V)
        result['data'][str(q)][name]={
          'reflection_coefficient':reflection(layers,q),
          'V_eV_nm2':V.tolist(),
          'eigenvalues_eV_nm2':ev.tolist(),
          'hermiticity_residual':float(np.max(np.abs(V-V.conj().T)))
        }
    VA=np.asarray(result['data'][str(q)]['A']['V_eV_nm2'])
    VB=np.asarray(result['data'][str(q)]['B']['V_eV_nm2'])
    result['data'][str(q)]['comparison']={
      'delta_V_B_minus_A_eV_nm2':(VB-VA).tolist(),
      'relative_frobenius_difference':float(np.linalg.norm(VB-VA)/np.linalg.norm(VA))
    }

# Independent quadrature convergence against production order.
for q in [0.1,0.2,0.5]:
    result['convergence'][str(q)]={}
    for name,layers in STACKS.items():
        Vref=project(q,layers,NPROD)
        result['convergence'][str(q)][name]={}
        for n in ORDERS:
            if n==NPROD: continue
            V=project(q,layers,n)
            result['convergence'][str(q)][name][str(n)+'_vs_'+str(NPROD)]=float(np.linalg.norm(V-Vref)/np.linalg.norm(Vref))

# Wavefunction orthonormality at an independently doubled quadrature order.
x,w=leggauss(2*NPROD)
ztop=-DEPTH
z=0.5*L*(x+1.0)+(ztop-L)
wz=0.5*L*w
xloc=z-(ztop-L)
phi=np.array([np.sqrt(2.0/L)*np.sin(n*pi*xloc/L) for n in SUBBANDS])
S=phi@np.diag(wz)@phi.T
result['checks']={
  'wavefunction_overlap_matrix':S.tolist(),
  'orthonormality_max_abs_error':float(np.max(np.abs(S-np.eye(len(S))))),
  'minimum_interaction_eigenvalue_over_all_q_stacks':min(
    min(result['data'][str(q)][name]['eigenvalues_eV_nm2']) for q in QS for name in STACKS),
  'maximum_hermiticity_residual':max(
    result['data'][str(q)][name]['hermiticity_residual'] for q in QS for name in STACKS)
}
# Exact gate-reflection check: finite positive y gives |r|<=1.
result['checks']['reflection_bound_max_abs_r']=max(abs(reflection(layers,q)) for q in QS for layers in STACKS.values())
result['provenance']={
  'python':platform.python_version(),'numpy':np.__version__,'scipy':__import__('scipy').__version__,
  'platform':platform.platform(),
  'cpu_model':subprocess.run(['sh','-c','grep -m1 "model name" /proc/cpuinfo | cut -d: -f2'],capture_output=True,text=True).stdout.strip(),
  'logical_cpu_count':subprocess.run(['getconf','_NPROCESSORS_ONLN'],capture_output=True,text=True).stdout.strip(),
  'input_sha256':hashlib.sha256(INPUT.read_bytes()).hexdigest(),
  'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}

OUTPUT.write_text(json.dumps(result,separators=(',',':'))+'\n')
print(json.dumps(result,indent=2))
