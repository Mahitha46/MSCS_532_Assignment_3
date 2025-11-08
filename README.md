# Assignment 3 – Understanding Algorithm Efficiency and Scalability

## Project Overview
This project explores **algorithm performance, efficiency, and scalability** by implementing and evaluating:

1. **Randomized Quicksort vs Deterministic Quicksort**
2. **Hash Table with Chaining for collision management**

The work includes implementation, complexity analysis, empirical benchmarking, and performance visualization.

---

## Repository Structure

```
├── randomized quicksort.py      # QuickSort implementation, benchmarking, CSV output, and graph generation
├── hashtable chaining.py        # Hash Table with chaining (insert, search, delete, auto-resize)
├── README.md               # Documentation and instructions
```

---

## How to Run

###  Run QuickSort Benchmark (Part 1)
```sh
python randomized quicksort.py
```
Tests 4 array types:  
- Random  
- Sorted  
- Reverse Sorted  
- Many Repeated Elements  

Compares:
- Randomized QuickSort (random pivot)
- Deterministic QuickSort (first element pivot)

Outputs:
- CSV performance results
- Runtime graph visualization



###  Run Hash Table with Chaining (Part 2)
```sh
python hashtable chaining.py
```
Supports:
- Insert
- Search
- Delete
- Collision resolution with chaining
- Automatic resizing when load factor > 0.75

## Key Observations

- **Randomized QuickSort avoids worst-case pivot imbalance**, keeping performance near O(n log n).
- **Deterministic QuickSort degrades to O(n²)** on sorted or reverse-sorted data.
- **Hash table efficiency depends on maintaining a low load factor**.
- **Dynamic resizing prevents performance degradation** with high insert volume.

---




