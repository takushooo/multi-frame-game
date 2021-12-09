# -*- coding:utf-8 -*-

states = ('left', 'right', 'stop')
observations = ('left', 'right', 'stop')
start_prob = {'left':0.0, 'right':0.0, 'stop':1.0}
transit_prob = {'left':{'left':0.50, 'right':0.25, 'stop':0.25},
                'right':{'left':0.25, 'right':0.50, 'stop':0.25},
                'stop':{'left':0.25, 'right':0.25, 'stop':0.50}}
emission_prob = {'left':{'left':0.50, 'right':0.25, 'stop':0.25},
                'right':{'left':0.25, 'right':0.50, 'stop':0.25},
                'stop':{'left':0.25, 'right':0.25, 'stop':0.50}}

def viterbi(observs,states,sp,tp,ep):
    """viterbi algorithm
    Output : labels estimated"""
    T = {} # present state
    for st in states:
        T[st] = (sp[st]*ep[st][observs[0]],[st])
    for ob in observs:
        T = next_state(ob,states,T,tp,ep)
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
                print(U)
    return U

if __name__=="__main__":
    #print(observations)
    a,b = viterbi(observations,states,
                  start_prob,transit_prob,emission_prob)
    print(b)
    print(a)