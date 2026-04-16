import numpy as np

def norm_matr(matrix):
    col_sum = np.sum(matrix, axis=0)
    return matrix / col_sum

def calc_weights(matrix):
    norm_matrix = norm_matr(matrix)
    weights = np.mean(norm_matrix, axis=1)
    return weights

def sravnenie_matrix(size):
    matrix = np.ones((size, size))
    print(f"Введите оценки сравнения для {size} элементов (от 1 до 9).")
    print("Для равенства введите 1.")
    for i in range(size):
        for j in range(i + 1, size):
            while True:
                try:
                    val = int(input(f"Значение для сравнения элемента {i + 1} со {j + 1} (от 1 до 9): "))
                    if 1 <= val <= 9:
                        matrix[i, j] = val
                        matrix[j, i] = 1 / val
                        break
                    else:
                        print("Введите число от 1 до 9.")
                except ValueError:
                    print("Некорректный ввод.")
    return matrix

def main():
    crit = int(input("Введите количество критериев (не менее 5): "))
    altern = int(input("Введите число альтернатив (не менее 3): "))

    if crit < 5:
        print("Количество критериев должно быть не менее 5.")
        return
    if altern < 3:
        print("Количество альтернатив должно быть не менее 3.")
        return

    print("Задайте значения сравнения для критериев:")
    crit_matrix = sravnenie_matrix(crit)
    print("Матрица критериев:")
    print(crit_matrix)
    crit_weights = calc_weights(crit_matrix)
    print("Вес критериев:", crit_weights)

    alt_weights = []

    for i in range(crit):
        print(f"\nВведите сравнения альтернатив по критерию {i + 1}:")
        alt_matrix = sravnenie_matrix(altern)
        print(f"\nМатрица альтернатив по критерию {i + 1}:")
        print(alt_matrix)
        alt_w = calc_weights(alt_matrix)
        print(f"Веса альтернатив по критерию {i + 1}:", alt_w)
        alt_weights.append(alt_w)

    alt_weights = np.array(alt_weights)

    final_scores = np.dot(alt_weights.T, crit_weights)

    print("Итоговые оценки альтернатив:")
    for i, score in enumerate(final_scores):
        print(f"Альтернатива {i + 1}: {score}")

    best = np.argmax(final_scores)
    print(f"\nЛучший университет — альтернатива {best + 1}.")

if __name__ == "__main__":
    main()