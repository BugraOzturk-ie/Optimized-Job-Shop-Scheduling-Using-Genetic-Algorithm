# -*- coding: utf-8 -*-
"""
Created on Fri Dec 20 20:24:03 2024
Fixed and Improved Version

@author: Buğra ÖZTÜRK
"""

import pandas as pd
import numpy as np
import random

# Çalışma süreleri matrisi (dakika)
wt = {
    "CNC 1": [60, 75, 105, 120, 150, 999999999, 999999999, 999999999, 999999999, 999999999],
    "CNC 2": [75, 60, 75, 105, 120, 150, 999999999, 999999999, 999999999, 999999999],
    "CNC 3": [105, 75, 60, 75, 105, 120, 150, 999999999, 999999999, 999999999],
    "CNC 4": [120, 105, 75, 60, 75, 105, 120, 150, 999999999, 999999999],
    "CNC 5": [150, 120, 105, 75, 60, 75, 105, 120, 150, 999999999],
    "CNC 6": [999999999, 150, 120, 105, 75, 60, 75, 105, 120, 150],
    "CNC 7": [999999999, 999999999, 150, 120, 105, 75, 60, 75, 105, 120],
    "CNC 8": [999999999, 999999999, 999999999, 150, 120, 105, 75, 60, 75, 105],
    "CNC 9": [999999999, 999999999, 999999999, 999999999, 150, 120, 105, 75, 60, 75],
    "CNC 10": [999999999, 999999999, 999999999, 999999999, 999999999, 150, 120, 105, 75, 60]
}

index = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"]
wtM = pd.DataFrame(wt, index=index)

demands = {
    "S1": 300, "S2": 350, "S3": 400, "S4": 450,
    "S5": 500, "S6": 500, "S7": 450, "S8": 400,
    "S9": 350, "S10": 300
}

CNC_list = ["CNC 1", "CNC 2", "CNC 3", "CNC 4", "CNC 5", 
            "CNC 6", "CNC 7", "CNC 8", "CNC 9", "CNC 10"]


def initialization():
    """
    Rastgele bir başlangıç çözümü (kromozom) oluşturur.
    Her sac için talep miktarını CNC makinelerine rastgele dağıtır.
    """
    scheduleM = pd.DataFrame(0, index=index, columns=CNC_list)
    
    for sheet in demands.keys():
        remaining_demand = demands[sheet]
        
        # Dirichlet dağılımı ile rastgele oranlar oluştur
        cuts = np.random.dirichlet(np.ones(len(CNC_list))) * remaining_demand
        cuts = np.round(cuts).astype(int)
        
        # Yuvarlama hatalarını düzelt
        difference = remaining_demand - cuts.sum()
        cuts[random.randint(0, len(CNC_list) - 1)] += difference
        
        scheduleM.loc[sheet] = cuts
    
    return scheduleM


def evaluation(chromosome):
    """
    Bir kromozomun fitness değerini (toplam maliyet) hesaplar.
    Düşük maliyet = daha iyi çözüm
    """
    cost = 0
    costM = (chromosome * wtM)
    
    # Tüm maliyetleri topla
    for sheet in costM.index:
        for cnc in costM.columns:
            cost += costM.loc[sheet, cnc]
    
    return cost


def selection(population):
    """
    Popülasyondan en iyi 2 bireyi (en düşük maliyetli) seçer.
    """
    # Maliyetleri hesapla
    costs = [(chromosome, evaluation(chromosome)) for chromosome in population]
    
    # Maliyete göre sırala (küçükten büyüğe)
    costs.sort(key=lambda x: x[1])
    
    parent1 = costs[0][0]
    parent2 = costs[1][0]
    
    print("\n" + "="*50)
    print("------Selection------")
    print(f'First Parent Cost: {costs[0][1]}')
    print(f'Second Parent Cost: {costs[1][1]}')
    print("="*50)
    
    return parent1, parent2


def crossover(parent1, parent2):
    """
    İki ebeveynden yeni bir çocuk oluşturur (uniform crossover).
    Her gen için rastgele anne veya babadan seçim yapar.
    """
    child = parent1.copy()
    
    for sheet in child.index:
        for cnc in child.columns:
            if random.random() < 0.5:
                child.loc[sheet, cnc] = parent1.loc[sheet, cnc]
            else:
                child.loc[sheet, cnc] = parent2.loc[sheet, cnc]
    
    # Talep kısıtını düzelt (her satır toplamı talebi karşılamalı)
    child = repair_chromosome(child)
    
    print("\n------Crossover------")
    print(f'Child Cost: {evaluation(child)}')
    
    return child


def mutation(child):
    """
    Çocuğa mutasyon uygular.
    Rastgele bir satırda (sac) iki CNC'nin değerlerini değiştirir.
    """
    mutated_child = child.copy()
    
    # Rastgele bir sac seç
    mutated_sheet = random.choice(index)
    
    # Rastgele iki farklı CNC seç
    mutated_cnc1 = random.choice(CNC_list)
    mutated_cnc2 = random.choice(CNC_list)
    
    while mutated_cnc1 == mutated_cnc2:
        mutated_cnc2 = random.choice(CNC_list)
    
    # İki genin değerlerini değiştir
    gen1 = mutated_child.loc[mutated_sheet, mutated_cnc1]
    gen2 = mutated_child.loc[mutated_sheet, mutated_cnc2]
    
    mutated_child.loc[mutated_sheet, mutated_cnc1] = gen2
    mutated_child.loc[mutated_sheet, mutated_cnc2] = gen1
    
    print("\n------Mutation------")
    print(f'Mutated Sheet: {mutated_sheet}, Swapped: {mutated_cnc1} <-> {mutated_cnc2}')
    print(f'Mutated Child Cost: {evaluation(mutated_child)}')
    
    return mutated_child


def repair_chromosome(chromosome):
    """
    Kromozomu onarır - her satır toplamının talebe eşit olmasını sağlar.
    """
    repaired = chromosome.copy()
    
    for sheet in repaired.index:
        current_sum = repaired.loc[sheet].sum()
        target = demands[sheet]
        
        if current_sum != target:
            difference = target - current_sum
            # Rastgele bir CNC'ye farkı ekle
            random_cnc = random.choice(CNC_list)
            repaired.loc[sheet, random_cnc] += difference
            
            # Negatif değerleri düzelt
            if repaired.loc[sheet, random_cnc] < 0:
                repaired.loc[sheet, random_cnc] = 0
                # Farkı başka bir yere dağıt
                remaining = target - repaired.loc[sheet].sum()
                for cnc in CNC_list:
                    if remaining == 0:
                        break
                    if repaired.loc[sheet, cnc] > 0:
                        repaired.loc[sheet, cnc] += remaining
                        break
    
    return repaired


def habitat(period=10, people=10):
    """
    Genetik algoritmanın ana döngüsü.
    
    period: Kaç nesil çalışacak
    people: Her nesilde kaç birey olacak
    """
    print("\n" + "="*70)
    print("GENETIC ALGORITHM STARTED")
    print(f"Generations: {period}, Population Size: {people}")
    print("="*70)
    
    best_ever_chromosome = None
    best_ever_cost = float('inf')
    
    for generation in range(period):
        print(f"\n{'#'*70}")
        print(f"GENERATION {generation + 1}/{period}")
        print(f"{'#'*70}")
        
        # Popülasyon oluştur
        population = []
        for person in range(people):
            chromosome = initialization()
            population.append(chromosome)
        
        # En iyi 2 ebeveyni seç
        parent1, parent2 = selection(population)
        
        # Çocuk oluştur
        child = crossover(parent1, parent2)
        
        # Mutasyon uygula
        mutated_child = mutation(child)
        
        # Bu nesildeki en iyi bireyi bul
        all_candidates = [parent1, parent2, child, mutated_child]
        costs = [(c, evaluation(c)) for c in all_candidates]
        costs.sort(key=lambda x: x[1])
        
        generation_best = costs[0][0]
        generation_best_cost = costs[0][1]
        
        print(f"\nGeneration {generation + 1} Best Cost: {generation_best_cost}")
        
        # Tüm zamanların en iyisini güncelle
        if generation_best_cost < best_ever_cost:
            best_ever_cost = generation_best_cost
            best_ever_chromosome = generation_best.copy()
            print(f"*** NEW BEST SOLUTION FOUND! Cost: {best_ever_cost} ***")
    
    print("\n" + "="*70)
    print("OPTIMIZATION COMPLETED")
    print("="*70)
    print(f'\nOptimized Cost: {best_ever_cost}')
    print(f'\nOptimized Schedule:\n{best_ever_chromosome}')
    
    # Talep kontrolü
    print("\n" + "="*70)
    print("DEMAND VERIFICATION")
    print("="*70)
    for sheet in index:
        total = best_ever_chromosome.loc[sheet].sum()
        target = demands[sheet]
        status = "✓" if total == target else "✗"
        print(f"{sheet}: Produced={total}, Demanded={target} {status}")
    
    return best_ever_chromosome


# Programı çalıştır
if __name__ == "__main__":
    champion = habitat(period=20, people=15)