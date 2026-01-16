#Mo Mohiuddin
#November 23, 2025
#Word Frequency

def main():
    #Dictionary to hold word count.
    word_counts = {}

    #Open the file
    with open('text-2.txt', 'r') as infile:
        for line in infile:
            #split each line into words through whitespaces
            words = line.split()

            for word in words:
                #make each word the same format
                word = word.strip('.,!?;:"()[]{}').lower()

                if word:
                    # add to dictionary and count
                    if word in word_counts:
                        word_counts[word] += 1
                    else:
                        word_counts[word] = 1

    #Display results
    print("Word frequencies in text-2.txt:\n")
    for word in sorted(word_counts):
        print(f'{word}: {word_counts[word]}')

main()
