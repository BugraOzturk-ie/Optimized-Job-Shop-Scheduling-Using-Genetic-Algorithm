# 🏭 Job Shop Scheduling with Genetic Algorithm

A Python implementation of a Genetic Algorithm (GA) to solve the Job Shop Scheduling Problem for CNC machine production planning.

## 📋 Problem Description

This project optimizes the production schedule for **10 different sheet metal parts (S1-S10)** across **10 CNC machines (CNC 1-10)**. Each machine has different processing times for each part, and some machines cannot process certain parts.

**Objective:** Minimize total production time while meeting all demand requirements.

## 🎯 Features

- **Genetic Algorithm Implementation** for job shop scheduling optimization
- **Constraint Handling** to ensure all production demands are met
- **Automated Repair Mechanism** to maintain solution feasibility
- **Detailed Progress Tracking** throughout the optimization process
- **Demand Verification** to validate the final solution

## 🛠️ Technologies Used

- Python 3.x
- NumPy
- Pandas

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/BugraOzturk-ie/Optimized-Job-Shop-Scheduling-Using-Genetic-Algorithm.git
cd Optimized-Job-Shop-Scheduling-Using-Genetic-Algorithm
```

2. Install required packages:
```bash
pip install numpy pandas
```

## 🚀 Usage

Run the main script:

```python
python Optimized Job Shop Scheduling Using Genetic Algorithm.py
```

Or use it as a module:

```python
from Optimized Job Shop Scheduling Using Genetic Algorithm.py import habitat

# Run with custom parameters
champion = habitat(period=20, people=15)
```

### Parameters

- `period`: Number of generations (default: 10)
- `people`: Population size per generation (default: 10)

## 📊 Problem Setup

### Production Demands

| Part | Demand |
|------|--------|
| S1   | 300    |
| S2   | 350    |
| S3   | 400    |
| S4   | 450    |
| S5   | 500    |
| S6   | 500    |
| S7   | 450    |
| S8   | 400    |
| S9   | 350    |
| S10  | 300    |

### Processing Time Matrix

The processing time varies for each part-machine combination. The value `999999999` indicates that a particular machine cannot process that specific part.

Example (in minutes):
- CNC 1 processing S1: 60 minutes
- CNC 1 processing S2: 75 minutes
- CNC 1 processing S6: Not possible (999999999)

## 🧬 Genetic Algorithm Components

### 1. Initialization
Creates random feasible solutions by distributing demand across available machines using Dirichlet distribution.

### 2. Evaluation (Fitness Function)
Calculates total production cost as:
```
Cost = Σ(Production Quantity × Processing Time)
```

### 3. Selection
Tournament selection - chooses the two best individuals from the population based on lowest cost.

### 4. Crossover
Uniform crossover - randomly inherits genes from both parents for each position.

### 5. Mutation
Swap mutation - randomly exchanges production quantities between two machines for a randomly selected part.

### 6. Repair
Ensures all demand constraints are satisfied after genetic operations.

## 📈 Algorithm Flow

```
1. Initialize population with random schedules
2. For each generation:
   a. Evaluate fitness of all individuals
   b. Select best two parents
   c. Create child through crossover
   d. Apply mutation to child
   e. Repair chromosome if needed
   f. Track best solution
3. Return optimal schedule
```

## 📝 Output Example

```
OPTIMIZATION COMPLETED
======================================================================
Optimized Cost: 245000

Optimized Schedule:
        CNC 1  CNC 2  CNC 3  CNC 4  CNC 5  CNC 6  CNC 7  CNC 8  CNC 9  CNC 10
S1         50    100     80     70      0      0      0      0      0       0
S2         60     90    100    100      0      0      0      0      0       0
...

DEMAND VERIFICATION
======================================================================
S1: Produced=300, Demanded=300 ✓
S2: Produced=350, Demanded=350 ✓
...
```

## 🔧 Customization

### Modify Processing Times

Edit the `wt` dictionary in the code:

```python
wt = {
    "CNC 1": [60, 75, 105, ...],
    "CNC 2": [75, 60, 75, ...],
    ...
}
```

### Modify Demands

Edit the `demands` dictionary:

```python
demands = {
    "S1": 300,
    "S2": 350,
    ...
}
```

### Adjust GA Parameters

Tune the genetic algorithm:

```python
# More generations for better optimization
champion = habitat(period=50, people=20)
```

## 📚 Algorithm Parameters Tuning Guide

| Parameter | Recommended Range | Effect |
|-----------|------------------|---------|
| `period` (generations) | 10-100 | More generations = better solution, longer runtime |
| `people` (population size) | 10-50 | Larger population = more diversity, slower per generation |

## 🧪 Testing

The algorithm includes built-in verification:
- ✅ Checks if all demands are met
- ✅ Validates solution feasibility
- ✅ Tracks best solution across generations

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


## 👤 Author

**Buğra ÖZTÜRK**

- GitHub: [@BugraOzturk-ie](https://github.com/BugraOzturk-ie)

## 🙏 Acknowledgments

- Inspired by classic Job Shop Scheduling Problems
- Genetic Algorithm implementation based on evolutionary computation principles
- Thanks to the open-source community for NumPy and Pandas

## 📞 Contact

For questions or suggestions, please open an issue or contact the author.
Mail: bugraozturk.ie@gmail.com
LinkedIn: https://www.linkedin.com/in/bugraozturk/
Instagram: https://www.instagram.com/endustricibugra/

⭐ If you found this project helpful, please consider giving it a star!
