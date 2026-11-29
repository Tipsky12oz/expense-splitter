What the program does: calculates how much each person should pay

Inputs: bill amount, tip percentage, number of people

Output: amount each person should pay

## Features

- Calculate total bill including tips
- Split bill equally between people
- Validate bill, tip and number of people

## Setup

Requirements:
- Git
- uv

Install uv:
https://docs.astral.sh/uv/getting-started/installation/

Clone the repository:

```powershell
git clone https://github.com/Tipsky12oz/expense-splitter.git
cd expense-splitter
```

## How to run
Run the application:

```powershell
uv run python expense_splitter_v2.py
```

## Example

Программа помогает посчитать счет с учетом процента чаевых и равномерно разделить этот счет на участников.
Пример ввода:
```Amount in bill: 99.99
tip percent: 12.5
Amount people: 3
Bill: €99.99, Tip: 12.50%, People: 3
Total: €112.49, Per person: €37.50
```

## Limitations

- Программа принимает только числовые значения.
- Дробные числа необходимо вводить через точку, например 99.99.
- При вводе текста вместо числа программа завершится с ValueError.
- Обработка некорректного текстового ввода будет добавлена в будущих версиях.