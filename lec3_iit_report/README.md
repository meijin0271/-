# IIT Toy Example: Coupling Strength and Integrated Information

This folder contains a simple Python program that illustrates an example of Integrated Information Theory (IIT).

## Idea

In IIT, integrated information measures how much information is lost when a system is divided into independent parts.

This example considers a simple two-unit system.  
When the coupling strength is low, the future states are close to independent.  
When the coupling strength is high, the two units behave more like an integrated whole.

Therefore, the KL divergence between the whole-system repertoire and the partitioned repertoire becomes larger.

## Plot

The following plot shows how integrated information φ changes as the coupling strength increases.

![IIT coupling plot](iit_coupling_plot.png)

## How to run

```bash
pip install numpy matplotlib
./iit_coupling_plot.py