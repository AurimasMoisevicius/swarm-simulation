# Swarm Simulation

Python ir Pygame pagrindu sukurta robotų spiečiaus simuliacija, skirta kolektyvinio sprendimų priėmimo algoritmų tyrimui.

## Naudojami algoritmai

- Individual Exploration
- Direct Comparison (DC)
- Direct Modulation of Voter-based Decisions (DMVD)
- Distributed Bayesian Belief Sharing (DBBS)
- Weighted-Mean Subsequence Reduced (W-MSR)

## Naudojamos bibliotekos

- pygame
- numpy

## Paleidimas

Sukurti virtualią aplinką:

```bash
python -m venv venv
```

Aktyvuoti virtualią aplinką:

```bash
venv\Scripts\activate
```

Įdiegti reikalingas bibliotekas:

```bash
pip install -r requirements.txt
```

Paleisti simuliaciją:

```bash
python src/main.py
```

## Konfigūracija

Pagrindiniai simuliacijos parametrai keičiami `Config.py` faile.

## Autorius

Aurimas Moisevičius