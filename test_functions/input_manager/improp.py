import random

states = ('left', 'right', 'stop')
start_prob = {'left':0.0, 'right':0.0, 'stop':0.0}

transit_prob = {'left': {'left':0.6666666666666666, 'right':0.0, 'stop': 0.3333333333333333},
                'right':{'left':0.0, 'right':0.72, 'stop':0.28},
                'stop': {'left':0.03333333333333333, 'right':0.05, 'stop':0.9166666666666666}}

def input_manager(states,sp,tp):
    T = {} # present state
    for st in states:
        T[st] = (sp[st],[st])
        prob,now_s = max([T[st] for st in T])
    for _ in range(10):
        T = next_state(states,T,tp,now_s[0])
        for st in T:
            prob,labels=T[st]
            print(labels)
            print(prob)
        prob,now_s = max([T[st] for st in T])
    prob,labels = max([T[st] for st in T])
    return prob,labels


def next_state(states,T,tp,now_s):
    """calculate a next state's probability, and get a next path"""
    U = {} # next state
    for next_s in states:
        U[next_s] = (0,[])
        p = T[now_s][0] * tp[now_s][next_s]
        if p >= U[next_s][0]:
            U[next_s] = [p,T[now_s][1]+[next_s]]
    return U

if __name__=="__main__":
    #prev_state = random.choice(states)
    for prev_state in states:
        start_prob = {'left':0.0, 'right':0.0, 'stop':0.0}
        start_prob[prev_state] = 1.0
        print('\n##################')
        print('start from \"%s\"' % prev_state)
        print('##################')
        input_manager(states,start_prob,transit_prob)

    #a,b = input_manager(states,start_prob,transit_prob)
    #print('\n##################')
    #print('maximum estimation')
    #print('##################')
    #print(b)
    #print(a)