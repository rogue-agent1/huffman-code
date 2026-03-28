#!/usr/bin/env python3
"""huffman_code - Huffman encoding with compression stats."""
import sys, heapq, collections

def build_tree(freq):
    heap = [[f, [c, '']] for c, f in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for pair in lo[1:]: pair[1] = '0' + pair[1]
        for pair in hi[1:]: pair[1] = '1' + pair[1]
        heapq.heappush(heap, [lo[0]+hi[0]] + lo[1:] + hi[1:])
    return sorted(heap[0][1:], key=lambda p: (len(p[1]), p[0]))

def encode(text):
    freq = collections.Counter(text)
    codes = {c: code for c, code in build_tree(freq)}
    encoded = ''.join(codes[c] for c in text)
    return encoded, codes, freq

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: huffman_code.py FILE | huffman_code.py -e TEXT"); return
    if args[0] == '-e': text = ' '.join(args[1:])
    else: text = open(args[0]).read()
    encoded, codes, freq = encode(text)
    orig_bits = len(text) * 8
    comp_bits = len(encoded)
    print("Huffman Codes:")
    for char, code in sorted(codes.items(), key=lambda x: len(x[1])):
        display = repr(char) if char in (' ','\n','\t') else char
        print(f"  {display:>6}: {code} ({freq[char]}x)")
    print(f"\nOriginal:   {orig_bits:,} bits ({len(text):,} chars)")
    print(f"Compressed: {comp_bits:,} bits")
    print(f"Ratio:      {comp_bits/orig_bits*100:.1f}% ({(1-comp_bits/orig_bits)*100:.1f}% saved)")

if __name__ == '__main__': main()
