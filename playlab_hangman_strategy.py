import random
WORDS='python coding puzzle arcade jungle rocket planet silver garden monkey bridge castle dragon forest guitar harbor island jacket kitten ladder magnet needle orange pencil quartz rabbit sunset turtle velvet window yellow zipper'.split()
def candidates(words,pattern,wrong):
    return [w for w in words if len(w)==len(pattern) and all(p=='_' and ch not in wrong or p==ch for p,ch in zip(pattern,w)) and not any(ch in wrong for ch in w)]
def next_letter(words,pattern,wrong,guessed):
    pool=candidates(words,pattern,wrong); freq={}
    for w in pool:
        for ch in set(w):
            if ch not in guessed: freq[ch]=freq.get(ch,0)+1
    return max(freq,key=freq.get),len(pool)
def play(secret):
    pattern=['_']*len(secret); wrong=set(); guessed=set(); log=[]
    while '_' in pattern and len(wrong)<6:
        letter,pool=next_letter(WORDS,''.join(pattern),wrong,guessed); guessed.add(letter)
        if letter in secret:
            for i,ch in enumerate(secret):
                if ch==letter: pattern[i]=ch
            log.append(f'{letter}: hit ({pool} candidates)')
        else:
            wrong.add(letter); log.append(f'{letter}: miss ({pool} candidates)')
    return ''.join(pattern),wrong,log
def main():
    secret=random.Random(6).choice(WORDS)
    pattern,wrong,log=play(secret)
    print('\n'.join(log)); print(f'Word: {pattern}  Wrong guesses: {len(wrong)}  Secret was: {secret}')
    assert pattern==secret and len(wrong)<6
    print('Self-check passed: frequency strategy solved the word in time.')
if __name__=='__main__': main()
