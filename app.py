import streamlit as st
import numpy as np
import pandas as pd
st.set_page_config(page_title='Theory of the Firm Lab',layout='wide')
st.title('Theory of the Firm | Interactive Laboratory')
mode=st.sidebar.radio('Edition',['Student','Lecturer'])
module=st.sidebar.radio('Module',['Cost minimization','Profit maximization','Integrated factor demand','Case bank'])
def num(label,v,minimum=1.): return st.number_input(label,min_value=minimum,value=float(v))
def show(steps):
 for i,s in enumerate(steps,1):
  with st.expander(f'Step {i}',expanded=mode=='Lecturer'): st.markdown(s)
if module=='Cost minimization':
 w=num('Wage',200); r=num('Capital rental',800); q=num('Required output',1000)
 l=q/10*np.sqrt(r/w); k=q/10*np.sqrt(w/r); c=w*l+r*k
 st.latex(r'Q=10\sqrt{LK}'); st.write(dict(L=float(l),K=float(k),Cost=float(c)))
 x=np.linspace(l*.25,l*2.2,200); st.line_chart(pd.DataFrame({'Isoquant':(q/10)**2/x,'Isocost':np.maximum(0,(c-w*x)/r)},index=x))
 show(['Minimize C = wL + rK.',f'Constraint: LK = {(q/10)**2:g}.',r'$MP_L/MP_K=K/L=w/r$.',f'Substitute K = {w/r:g}L into the constraint.',f'L = {l:.2f}, K = {k:.2f}.',f'C = {c:.2f}; vertical intercept = {c/r:.2f}; horizontal intercept = {c/w:.2f}.'])
elif module=='Profit maximization':
 p=num('Price',80,0.); f=num('Fixed cost',400,0.); b=num('Linear cost coefficient',20,0.); a=num('Quadratic coefficient',1,.01)
 q=max(0,(p-b)/(2*a)); c=f+b*q+a*q*q; profit=p*q-c
 st.latex(r'TC=F+bQ+aQ^2'); st.write(dict(Output=q,Revenue=p*q,Cost=c,Profit=profit)); st.write('Shut down' if q==0 else 'Produce at a loss' if profit< -1e-8 else 'Break even' if abs(profit)<1e-8 else 'Produce at a profit')
 x=np.linspace(max(.1,q/20),max(10,q*1.8,2*np.sqrt(f/a)),200); st.line_chart(pd.DataFrame({'MC':b+2*a*x,'AVC':b+a*x,'ATC':f/x+b+a*x,'Price':p},index=x))
 show([f'TR = {p:g}Q.',f'Profit = ({p:g} − {b:g})Q − {a:g}Q² − {f:g}.',f'FOC: {p-b:g} − {2*a:g}Q = 0.',f'SOC: −{2*a:g} < 0.',f'Impose Q ≥ 0: Q* = {q:.2f}.',f'Profit = {profit:.2f}; shutdown profit = −{f:g}; break-even threshold = {b+2*np.sqrt(a*f):.2f}.'])
elif module=='Integrated factor demand':
 w=num('Wage',200); r=num('Capital rental',800); p=num('Output price',160,0.); t=num('Fixed output target',1000)
 d=2*np.sqrt(w*r)/10000; q=p/(2*d)
 def inputs(x): return [(x/100)**2*np.sqrt(r/w),(x/100)**2*np.sqrt(w/r),d*x*x]
 st.latex(r'Q=100(LK)^{1/4}'); st.table(pd.DataFrame({'Conditional':[t,*inputs(t)],'Unconditional':[q,*inputs(q)]},index=['Output','Labor','Capital','Cost'])); st.metric('Maximum profit',f'{p*q-d*q*q:.2f}')
 show(['Minimize input expenditure at fixed output.',r'$LK=(Q/100)^4$, and $K/L=w/r$.',r'$L^c=(Q/100)^2\sqrt{r/w}$; $K^c=(Q/100)^2\sqrt{w/r}$.',f'C(Q) = {d:.6f}Q².',f'Set P = MC = {2*d:.6f}Q; Q* = {q:.2f}.','Substitute Q* into conditional demands to obtain unconditional demands.'])
else:
 cases=[
 ('Technology selection','A uses (100,20), B (60,40), C (20,100); w=500, r=1000. Find minimum cost.',70000,['Calculate wL+rK for each.','A=70000; B=70000; C=110000.','A and B tie.']),
 ('Isocost','C=80000, w=200, r=800. Find vertical intercept.',100,['Rearrange K=C/r−(w/r)L.','Set L=0.','80000/800=100.']),
 ('Bakery','Q=10√(LK), w=200, r=800, target=1000. Find minimum cost.',80000,['LK=10000.','K/L=1/4.','L=200, K=50.','Cost=80000.']),
 ('Wage shock','Same bakery, wage rises to 800. Find labor.',100,['K/L=1.','LK=10000.','L=K=100.']),
 ('Substitutes','Q=2L+4K, w=12,r=16,target=120. Find cost.',480,['Labor costs 6 per output; capital costs 4.','Use K=30, L=0.','Cost=480.']),
 ('Complements','Q=min(L/2,K/3), w=10,r=20,target=50. Find cost.',4000,['L=100, K=150.','Cost=1000+3000=4000.']),
 ('Short run','Q=10√(LK), K=50,w=200,r=800,target=2000. Find cost.',200000,['L=800.','Variable cost=160000; fixed cost=40000.','Total=200000.']),
 ('Capacity','Unit costs 300,600,1000; capacities 200,600,800. Target 1000. Find cost.',620000,['Use cheapest capacity first.','Allocate 200,600,200.','Cost=620000.']),
 ('Competitive firm','P=80, TC=400+20Q+Q². Find profit.',500,['MR=80; MC=20+2Q.','Q=30; SOC=-2.','TR=2400; TC=1900; profit=500.']),
 ('Loss minimization','P=40, same TC. Find output.',10,['40=20+2Q.','Q=10; AVC=30.','Profit=-300 exceeds shutdown profit=-400.']),
 ('Shutdown','P=15, same TC. Find output.',0,['Stationary output=-2.5 is infeasible.','P below AVC for positive output.','Q=0.']),
 ('Break even','TC=400+20Q+Q². Find break-even price.',60,['ATC=400/Q+20+Q.','Derivative=-400/Q²+1.','Q=20; ATC=60.']),
 ('Monopoly','P=100−Q, TC=100+20Q. Find optimal price.',60,['MR=100−2Q; MC=20.','Q=40; SOC=-2.','P=60.']),
 ('Input choice','Q=100(LK)^0.25, p=160,w=200,r=800. Find optimal output.',1000,['Conditional demands imply C=.08Q².','MC=.16Q.','160=.16Q; Q=1000.']),
 ('Price shock','Same technology and inputs, p=320. Find unconditional labor.',800,['320=.16Q; Q=2000.','L=2(Q/100)²=800.']),
 ('CRS','Q=10√(LK), w=200,r=800,p=90. Finite maximum? 1=yes, 0=no.',0,['C=80Q.','Profit=10Q.','Unbounded: answer 0.'])]
 i=st.selectbox('Choose case',range(len(cases)),format_func=lambda i:f'{i+1}. {cases[i][0]}'); name,question,answer,steps=cases[i]; st.subheader(name); st.write(question); x=st.text_input('Numerical answer',key=f'answer{i}');
 if st.button('Check answer'):
  try: st.success('Correct') if abs(float(x)-answer)<=max(.01,abs(answer)*.0001) else st.error('Try again.')
  except ValueError: st.error('Enter a number.')
 show(steps)
 if mode=='Lecturer': st.write('Answer:',answer)
st.caption('Illustrative data in monetary units. Student mode is for practice, not secure assessment.')
