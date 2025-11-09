import heapq

# A Huffman Tree Node
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Define comparison for the priority queue
    def __lt__(self, other):
        return self.freq < other.freq


# Function to generate Huffman Codes using a greedy approach
def huffman_encoding(characters, frequencies):
    heap = []

    # Step 1: Create a min-heap with all characters
    for i in range(len(characters)):
        heapq.heappush(heap, Node(characters[i], frequencies[i]))

    # Step 2: Repeat until heap has only one node
    while len(heap) > 1:
        # Extract two smallest frequency nodes
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        # Combine them into a new internal node
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        # Push the merged node back to heap
        heapq.heappush(heap, merged)

    # Step 3: Root node is the top of heap
    root = heap[0]

    # Step 4: Generate Huffman Codes
    huffman_codes = {}
    generate_codes(root, "", huffman_codes)
    return huffman_codes


# Helper function to generate Huffman codes recursively
def generate_codes(node, code, huffman_codes):
    if node is None:
        return

    # If it's a leaf node, assign the code
    if node.char is not None:
        huffman_codes[node.char] = code

    generate_codes(node.left, code + "0", huffman_codes)
    generate_codes(node.right, code + "1", huffman_codes)


# Example Input
chars = ['A', 'B', 'C', 'D', 'E', 'F']
freq = [5, 9, 12, 13, 16, 45]

# Step 5: Perform Huffman Encoding
codes = huffman_encoding(chars, freq)

# Display Result
print("Character\tFrequency\tHuffman Code")
for char in codes:
    print(f"{char}\t\t{freq[chars.index(char)]}\t\t{codes[char]}")
