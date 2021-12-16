import random

l = []
l.append('pm')
for i in range(3):
    tmp = 'p'+str(i+1)
    l.append(tmp)
    tmp = 'm'+str(i+1)
    l.append(tmp)

states = tuple(l)

start_prob = {l[i]:0.0 for i in range(0, len(l))}
start_prob['pm'] = 1.0
print(start_prob)

transit_prob = {l[i]:{l[j] for j in range(0, len(l))} for i in range(0, len(l))}
print(transit_prob['pm'])

def input_manager(states,sp,tp):
    T = {} # present state
    for st in states:
        T[st] = (sp[st],[st])
    for _ in range(3):
        T = next_state(states,T,tp)
        for st in T:
            prob,labels=T[st]
            print(labels)
            print(prob)
    prob,labels = max([T[st] for st in T])
    return prob,labels


def next_state(states,T,tp):
    """calculate a next state's probability, and get a next path"""
    U = {} # next state
    for next_s in states:
        U[next_s] = (0,[])
        for now_s in states:
            p = T[now_s][0] * tp[now_s][next_s]
            if p > U[next_s][0]:
                U[next_s] = [p,T[now_s][1]+[next_s]]
    return U

if __name__=="__main__":
    prev_state = random.choice(states)
    start_prob[prev_state] = 1.0
    input_manager(states,start_prob,transit_prob)

    #a,b = input_manager(states,start_prob,transit_prob)
    #print('\n##################')
    #print('maximum estimation')
    #print('##################')
    #print(b)
    #print(a)