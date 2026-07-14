# Cutting a Graph Can Destroy Integrated Information

## Overview

This folder contains a simple Python program for this week's report assignment.

The program generates a figure showing how cutting a directed graph can destroy integrated information. The example uses a small two-part system with two nodes, **A** and **B**.

## Assignment topic

I selected the following topic:

> 3. how cutting a graph can destroy integrated information

## Idea

In the original graph, node A and node B influence each other through directed edges:

- A → B
- B → A

This means that the behavior of the whole system depends on the interaction between the two parts. In the language of integrated information, the system is more than two independent parts because information can circulate between A and B.

When the graph is cut, the cross-partition edges are removed. After the cut, A and B become closer to two independent systems.

## Relation to integrated information

Integrated information measures how much information is lost when a system is divided into independent parts.

In this simple example, I use a basic proxy for integrated information:

\[
\phi = \text{number of directed edges crossing the partition}
\]

Before cutting the graph, there are two cross-partition edges:

\[
A \rightarrow B,\quad B \rightarrow A
\]

Therefore:

\[
\phi = 2
\]

After cutting the graph, there are no cross-partition edges:

\[
\phi = 0
\]

This shows that cutting the graph destroys the interaction between the two parts and reduces the integrated information.

## Output figure

The generated figure has three parts:

1. the original coupled graph;
2. the cut graph;
3. a bar plot showing that the integrated information proxy decreases from 2 to 0.

## How to run

Install the required package if necessary:

```bash
pip install matplotlib
```

Then run:

```bash
python cut_graph_integrated_information.py
```

The script will create:

```text
graph_cut_integrated_information_fixed.png
```

## Note

This is a simplified educational example. The value of \(\phi\) used here is not the full mathematical definition used in Integrated Information Theory. It is a simple proxy that helps visualize the basic idea: when the connection between parts is removed, the system loses integration.
