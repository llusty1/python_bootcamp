with open('sample_file9.txt') as f:
    words = f.read().splitlines()


    words_and_length = dict()
    for w in words:
        words_and_length[w] = len(w)

    for k, v in words_and_length.items():
        print(f'{k} -> {v}')