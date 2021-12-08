# -*- coding:utf-8 -*-

states = ('0', '1', '2', '3', '4')
observations = ('left', 'right', 'stop')
start_prob = {'0':0.0, '1':0.0, '2':1.0, '3':0.0, '4':0.0}
transit_prob = {'0':{'0':0.75, '1':0.25, '2':0.00, '3':0.00, '4':0.00},
                '1':{'0':0.25, '1':0.50, '2':0.25, '3':0.00, '4':0.00},
                '2':{'0':0.00, '1':0.25, '2':0.50, '3':0.25, '4':0.00},
                '3':{'0':0.00, '1':0.00, '2':0.25, '3':0.50, '4':0.25},
                '4':{'0':0.00, '1':0.00, '2':0.00, '3':0.25, '4':0.75}}
emission_prob = {'0':{'left':0.25, 'right':0.25, 'stop':0.50},
                 '1':{'left':0.25, 'right':0.25, 'stop':0.50},
                 '2':{'left':0.25, 'right':0.25, 'stop':0.50},
                 '3':{'left':0.25, 'right':0.25, 'stop':0.50},
                 '4':{'left':0.25, 'right':0.25, 'stop':0.50}}

def viterbi(observs,states,sp,tp,ep):
    """viterbi algorithm
    Output : labels estimated"""
    T = {} # present state
    for st in states:
        T[st] = (sp[st]*ep[st][observs[0]],[st])
    for ob in observs:
        T = next_state(ob,states,T,tp,ep)
    #print(T)
    prob,labels = max([T[st] for st in T])
    return prob,labels


def next_state(ob,states,T,tp,ep):
    """calculate a next state's probability, and get a next path"""
    U = {} # next state
    for next_s in states:
        U[next_s] = (0,[])
        for now_s in states:
            p = T[now_s][0] * tp[now_s][next_s] * ep[next_s][ob]
            if p > U[next_s][0]:
                U[next_s] = [p,T[now_s][1]+[next_s]]
    #print(U)
    return U

if __name__=="__main__":
    #print(observations)
    a,b = viterbi(observations,states,
                  start_prob,transit_prob,emission_prob)
    print(b)
    print(a)