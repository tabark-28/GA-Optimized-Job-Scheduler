#!/usr/bin/env python3
import sys
import pandas as pd
import matplotlib.pyplot as plt
from scheduler import Job, JobScheduler, GeneticAlgorithmScheduler

def load_jobs(csv_file: str = 'jobs_data.csv') -> list:
    try:
        df = pd.read_csv(csv_file)
        return [Job(row['id'], float(row['duration'])) for _, row in df.iterrows()]
    except FileNotFoundError:
        print(f"{csv_file} not found. Using default data.")
        return []

def plot_results(history: list, save_path: str = 'ga_convergence.png'):
    plt.figure(figsize=(12, 7))
    plt.plot(history, 'b-', linewidth=2, marker='o', markersize=3)
    plt.xlabel('Generation')
    plt.ylabel('Best Makespan (s)')
    plt.title('Genetic Algorithm Convergence')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Plot saved: {save_path}")
    plt.show()

def main():
    jobs = load_jobs()
    if not jobs:
        jobs_data = [('A',100),('B',5),('C',80),('D',3),('E',7),('F',20),('G',15),('H',90),('I',10),('J',25)]
        jobs = [Job(id_, dur) for id_, dur in jobs_data]
    
    print("Advanced Job Scheduling with Genetic Algorithm")
    print(f"{len(jobs)} jobs | Processors: 2")
    for job in jobs: print(f"{job.id}: {job.duration}s")
    print()
    
    fifo = JobScheduler(jobs)
    fifo_time, fifo_order = fifo.schedule_fifo()
    print("FIFO Baseline:")
    print(f"{', '.join(fifo_order)} | Makespan: {fifo_time:.2f}s")
    
    ga = GeneticAlgorithmScheduler(jobs)
    best_schedule, ga_time, exec_time = ga.run()
    improve_pct = (fifo_time - ga_time) / fifo_time * 100
    
    print("\nGenetic Algorithm:")
    print(f"Makespan: {ga_time:.2f}s (Improvement: {improve_pct:.1f}%)")
    print(f"Order: {', '.join(j.id for j in best_schedule)}")
    print(f"GA Execution Time: {exec_time:.2f}s")
    
    plot_results(ga.best_makespan_history)

if __name__ == "__main__":
    main()