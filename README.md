# AA* Pathfinding Algorithm with Heuristic Tuning
Starting systematic benchmarking on 5 map configurations...
  -> Completed Map 1 with Manhattan. Nodes: 277
  -> Completed Map 1 with Euclidean. Nodes: 302
  -> Completed Map 2 with Manhattan. Nodes: 144
  -> Completed Map 2 with Euclidean. Nodes: 217
  -> Completed Map 3 with Manhattan. Nodes: 789
  -> Completed Map 3 with Euclidean. Nodes: 1994
  -> Completed Map 4 with Manhattan. Nodes: 1234
  -> Completed Map 4 with Euclidean. Nodes: 1605
  -> Completed Map 5 with Manhattan. Nodes: 1373
  -> Completed Map 5 with Euclidean. Nodes: 7129

================================================================================
### 📊 Tabular Summary of Benchmarking Results (Deliverable 3)
================================================================================
╒══════════════════════════╤═════════════════════════════════╤═══════════════════════════╤═══════════════════════╤═════════════════════════════════╤═══════════════════════════╤═══════════════════════╕
│ Map Configuration        │   H1 (Manhattan) Nodes Expanded │   H1 (Manhattan) Time (s) │   H1 (Manhattan) Cost │   H2 (Euclidean) Nodes Expanded │   H2 (Euclidean) Time (s) │   H2 (Euclidean) Cost │
╞══════════════════════════╪═════════════════════════════════╪═══════════════════════════╪═══════════════════════╪═════════════════════════════════╪═══════════════════════════╪═══════════════════════╡
│ Map 1 (20x20, 10% Obs)   │                             277 │                  0.001985 │                    38 │                             302 │                  0.001299 │                    38 │
├──────────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┤
│ Map 2 (20x20, 30% Obs)   │                             144 │                  0.000429 │                    42 │                             217 │                  0.000742 │                    42 │
├──────────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┤
│ Map 3 (50x50, 10% Obs)   │                             789 │                  0.013768 │                    98 │                            1994 │                  0.01953  │                    98 │
├──────────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┤
│ Map 4 (50x50, 30% Obs)   │                            1234 │                  0.013704 │                   106 │                            1605 │                  0.01264  │                   106 │
├──────────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┼─────────────────────────────────┼───────────────────────────┼───────────────────────┤
│ Map 5 (100x100, 20% Obs) │                            1373 │                  0.034691 │                   198 │                            7129 │                  0.106616 │                   198 │
╘══════════════════════════╧═════════════════════════════════╧═══════════════════════════╧═══════════════════════╧═════════════════════════════════╧═══════════════════════════╧═══════════════════════╛

================================================================================

### 📝 Analysis and Justification (Deliverable 4)
--------------------------------------------------
Based on the data above, you would perform the final analysis.

**Key points to discuss in your final submission:**
* **Path Cost:** Since both heuristics are admissible, the path cost (Total Path Cost) should be identical for both (as A* guarantees optimality). If they differ, check your cost calculation or if one path failed.
* **Speed/Nodes Expanded (The Trade-off):**
    * **Manhattan (H1):** This heuristic is generally 'more informed' (closer to the true cost) on a grid with non-diagonal movement and simple terrain. It should expand **fewer nodes** than Euclidean.
    * **Euclidean (H2):** This heuristic is 'less informed' (less accurate for grid movement) and tends to **over-explore** non-optimal directions, resulting in **more nodes expanded** and potentially **higher execution time**.
* **Conclusion:** Justify which heuristic provides the **best trade-off**. Usually, the **Manhattan** distance is the most efficient and accurate admissible heuristic for standard 4-directional grid pathfinding, offering the best speed (fewer nodes expanded) for the same optimal result (cost).
