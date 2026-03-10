import random
import numpy as np
from typing import List, Tuple
from dataclasses import dataclass

@dataclass
class Job:
    id: str
    duration: float

class JobScheduler:
    def __init__(self, jobs: List[Job]):
        self.jobs = jobs
    
    def schedule_fifo(self) -> Tuple[float, List[str]]:
        total_time = sum(job.duration for job in self.jobs)
        return total_time, [job.id for job in self.jobs]

class GeneticAlgorithmScheduler:
    def __init__(self, jobs: List[Job], num_processors: int = 2, population_size: int = 100,
                 generations: int = 200, mutation_rate: float = 0.1, tournament_size: int = 5):
        self.jobs = jobs
        self.num_processors = num_processors
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.tournament_size = tournament_size
        self.population = self._initialize_population()
        self.best_makespan_history = []
    
    def _initialize_population(self) -> List[List[Job]]:
        return [random.sample(self.jobs, len(self.jobs)) for _ in range(self.population_size)]
    
    def _calculate_makespan(self, schedule: List[Job]) -> float:
        processor_loads = np.zeros(self.num_processors)
        for job in schedule:
            min_idx = np.argmin(processor_loads)
            processor_loads[min_idx] += job.duration
        return float(np.max(processor_loads))
    
    def _fitness(self, schedule: List[Job]) -> float:
        return -self._calculate_makespan(schedule)
    
    def _tournament_selection(self) -> Tuple[List[Job], List[Job]]:
        def select():
            tournament = random.sample(self.population, self.tournament_size)
            return max(tournament, key=self._fitness)
        return select(), select()
    
    def _order_crossover(self, parent1: List[Job], parent2: List[Job]) -> List[Job]:
        n = len(parent1)
        start, end = sorted(random.sample(range(n), 2))
        child = [None] * n
        child[start:end] = parent1[start:end]
        remaining = [job for job in parent2 if job not in set(child[start:end])]
        j = 0
        for i in range(n):
            if child[i] is None:
                child[i] = remaining[j]
                j += 1
        return child
    
    def _mutate(self, individual: List[Job]) -> List[Job]:
        ind = individual[:]
        if random.random() < self.mutation_rate:
            i, j = random.sample(range(len(ind)), 2)
            ind[i], ind[j] = ind[j], ind[i]
        return ind
    
    def run(self) -> Tuple[List[Job], float, list]:
        import time
        start_time = time.time()
        best_schedule = None
        best_fitness = float('-inf')
        
        for gen in range(self.generations):
            self.population.sort(key=self._fitness, reverse=True)
            current_best = self.population[0]
            self.best_makespan_history.append(-self._fitness(current_best))
            
            if self._fitness(current_best) > best_fitness:
                best_fitness = self._fitness(current_best)
                best_schedule = current_best[:]
            
            next_population = [current_best]
            while len(next_population) < self.population_size:
                parent1, parent2 = self._tournament_selection()
                child = self._order_crossover(parent1, parent2)
                child = self._mutate(child)
                next_population.append(child)
            self.population = next_population
        
        exec_time = time.time() - start_time
        return best_schedule, -best_fitness, exec_time