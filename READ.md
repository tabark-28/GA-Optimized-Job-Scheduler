# Genetic Algorithm Job Scheduling

## Overview

This project implements an advanced job scheduling system using a Genetic Algorithm to optimize the execution order of jobs across multiple processors.

The system compares the performance of the Genetic Algorithm with a traditional FIFO (First-In First-Out) scheduling strategy and demonstrates how evolutionary optimization can significantly reduce the overall completion time (makespan).

## Problem Description

In computing systems, multiple jobs must be scheduled on limited processors. Poor scheduling can increase the total execution time and reduce system efficiency.

This project addresses the Job Scheduling Problem by applying a Genetic Algorithm to search for near-optimal job sequences that minimize the makespan.

## Algorithms Implemented

* Genetic Algorithm (GA)
* FIFO Scheduling (Baseline comparison)

## Genetic Algorithm Components

The GA implementation includes several evolutionary techniques:

* Population initialization with random job sequences
* Tournament selection
* Order Crossover (OX1)
* Swap mutation
* Elitism strategy (best individual survives)

## Features

* Multi-processor job scheduling
* Accurate makespan calculation
* Genetic optimization of job order
* Performance comparison between GA and FIFO
* Convergence visualization using graphs
* CSV job input support

## Project Structure

main.py
Entry point of the program. Handles data loading, execution of algorithms, and result visualization.

scheduler.py
Contains the core scheduling logic including:

* Job class
* FIFO scheduler
* Genetic Algorithm scheduler

## Installation

Install the required Python libraries:

pip install pandas numpy matplotlib

## Running the Project

Run the main program:

python main.py

If no CSV file is found, the program automatically generates a default dataset.

## Input Format

The project can load jobs from a CSV file named:

jobs_data.csv

Example format:

id,duration
A,100
B,5
C,80

## Output

The program prints:

* Job list
* FIFO scheduling result
* Genetic Algorithm optimized schedule
* Makespan improvement percentage
* GA execution time

It also generates a convergence graph:

ga_convergence.png

This graph shows how the Genetic Algorithm improves the solution across generations.

## Example Output

FIFO Baseline:
A, B, C, D ... | Makespan: 355s

Genetic Algorithm:
Makespan: 210s (Improvement: 40%)
Order: B, D, J, A, ...

## Technologies Used

Python
pandas
numpy
matplotlib


## Author
Tabark Khailed
Artificial Intelligence Student  
Optimization Algorithms & Machine Learning Projects
