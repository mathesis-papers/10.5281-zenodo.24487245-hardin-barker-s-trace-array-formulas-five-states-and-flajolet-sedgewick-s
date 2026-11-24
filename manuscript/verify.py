import hashlib
import itertools
import json
from math import comb
from pathlib import Path


def array_count(height, width):
    positions = [
        tuple((row + offset) * width + column + offset for offset in range(3))
        for row in range(height - 2)
        for column in range(width - 2)
    ]
    block_width = width - 2
    neighbors = []
    for row in range(height - 2):
        for column in range(block_width):
            index = row * block_width + column
            if column + 1 < block_width:
                neighbors.append((index, index + 1))
            if row + 1 < height - 2:
                neighbors.append((index, index + block_width))
    count = 0
    for bits in range(1 << (height * width)):
        traces = [sum((bits >> position) & 1 for position in triple) for triple in positions]
        if all(traces[left] != traces[right] for left, right in neighbors):
            count += 1
    return count


def row_extension_counts(maximum):
    rows = list(itertools.product((0, 1), repeat=3))
    states = {}
    for first in rows:
        for middle in rows:
            for last in rows:
                key = (middle, last, first[0] + middle[1] + last[2])
                states[key] = states.get(key, 0) + 1
    counts = {1: sum(states.values())}
    for index in range(2, maximum + 1):
        following = {}
        for (first, middle, previous_trace), multiplicity in states.items():
            for last in rows:
                trace = first[0] + middle[1] + last[2]
                if trace != previous_trace:
                    key = (middle, last, trace)
                    following[key] = following.get(key, 0) + multiplicity
        states = following
        counts[index] = sum(states.values())
    return counts


def quadratic_product(left, right):
    return (
        left[0] * right[0] + 13 * left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def rectangular_row_counts(width, maximum):
    rows = list(itertools.product((0, 1), repeat=width))
    initial = {}
    for first, middle, last in itertools.product(rows, repeat=3):
        traces = tuple(first[column] + middle[column + 1] + last[column + 2]
                       for column in range(width - 2))
        if all(left != right for left, right in zip(traces, traces[1:])):
            key = (middle, last, traces)
            initial[key] = initial.get(key, 0) + 1
    keys = list(initial)
    indices = {key: index for index, key in enumerate(keys)}
    transitions = []
    for first, middle, previous in keys:
        targets = []
        for last in rows:
            traces = tuple(first[column] + middle[column + 1] + last[column + 2]
                           for column in range(width - 2))
            if (all(left != right for left, right in zip(traces, traces[1:]))
                    and all(left != right for left, right in zip(previous, traces))):
                targets.append(indices[(middle, last, traces)])
        transitions.append(targets)
    vector = [initial[key] for key in keys]
    counts = {}
    for index in range(1, maximum + 1):
        counts[index] = sum(vector)
        following = [0] * len(keys)
        for multiplicity, targets in zip(vector, transitions):
            for target in targets:
                following[target] += multiplicity
        vector = following
    return counts


def matrix_product(left, right):
    return [[sum(first * second for first, second in zip(row, column))
             for column in zip(*right)] for row in left]


def polynomial_product(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for first_degree, first_value in enumerate(left):
        for second_degree, second_value in enumerate(right):
            result[first_degree + second_degree] += first_value * second_value
    return result


def characteristic_polynomial(matrix):
    size = len(matrix)
    result = [0] * (size + 1)
    for permutation in itertools.permutations(range(size)):
        inversions = sum(permutation[first] > permutation[second]
                         for first in range(size) for second in range(first + 1, size))
        term = [(-1) ** inversions]
        for row, column in enumerate(permutation):
            factor = [-matrix[row][column], 1] if row == column else [-matrix[row][column]]
            term = polynomial_product(term, factor)
        for degree, value in enumerate(term):
            result[degree] += value
    return result


def width_four_checks(root):
    source = root / 'a185859-bfile.txt'
    terms = {int(line.split()[0]): int(line.split()[1])
             for line in source.read_text().splitlines()
             if line.strip() and not line.startswith('#')}
    assert sorted(terms) == list(range(1, 201))
    representatives = [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2)]
    weights = {}
    for word in itertools.product((0, 1), repeat=4):
        state = (sum(word[:3]), sum(word[1:]))
        weights[state] = weights.get(state, 0) + 1
    def permitted(previous, following):
        return (following[0] != previous[0] and following[0] != previous[1]
                and following[1] != previous[1])
    def complement(state):
        return (3 - state[0], 3 - state[1])
    def boundary(state):
        return 8 - sum(comb(3, value) for value in set(state))
    matrix = [[weights[target] * sum(permitted(source_state, target)
               for source_state in [previous, complement(previous)])
               for previous in representatives] for target in representatives]
    assert matrix == [[1, 1, 1, 2, 2], [1, 1, 1, 1, 1], [1, 1, 1, 1, 0],
                      [6, 3, 3, 3, 0], [4, 0, 2, 0, 0]]
    polynomial = [6, -24, 36, -17, -6, 1]
    assert characteristic_polynomial(matrix) == polynomial
    powers = [[[int(row == column) for column in range(5)] for row in range(5)]]
    for degree in range(5):
        powers.append(matrix_product(powers[-1], matrix))
    assert all(sum(polynomial[degree] * powers[degree][row][column]
                   for degree in range(6)) == 0
               for row in range(5) for column in range(5))
    vector = [weights[state] * boundary(state) for state in representatives]
    full = {state: weight * boundary(state) for state, weight in weights.items()}
    normalized = {1: 22}
    for index in range(2, 201):
        value = sum(boundary(state) * entry for state, entry in zip(representatives, vector))
        assert 2 * value == sum(boundary(state) * entry for state, entry in full.items())
        assert all(full[state] == full[complement(state)] == entry
                   for state, entry in zip(representatives, vector))
        normalized[index] = value
        vector = [sum(entry * count for entry, count in zip(row, vector)) for row in matrix]
        full = {target: weights[target] * sum(count for previous, count in full.items()
                if permitted(previous, target)) for target in weights}
    independent = rectangular_row_counts(4, 200)
    for index in range(1, 201):
        assert normalized[index] == terms[index]
        assert independent[index] == 128 * normalized[index]
    for index in range(1, 196):
        assert sum(polynomial[degree] * normalized[index + degree] for degree in range(6)) == 0
    coefficients = {0: 0, **normalized}
    denominator = [1, -6, -17, 36, -24, 6]
    numerator = {1: 22, 2: 32, 3: -104, 4: 84, 5: -24}
    for degree in range(201):
        assert sum(value * coefficients.get(degree - shift, 0)
                   for shift, value in enumerate(denominator)) == numerator.get(degree, 0)
    literal = {index: array_count(index + 2, 4) for index in range(1, 4)}
    assert all(count == independent[index] for index, count in literal.items())
    return {
        'literal_array_counts': literal,
        'independent_row_extension_range': [1, 200],
        'ten_state_and_five_state_range': [2, 200],
        'recurrence_index_range': [1, 195],
        'generating_function_product_degree_range': [0, 200],
        'matrix': matrix,
        'characteristic_polynomial_constant_first': polynomial,
        'matrix_polynomial_identity': 'zero matrix',
        'published_terms_compared': 200,
        'published_table_url': 'https://oeis.org/A185859/b185859.txt',
        'published_table_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    }


def rectangular_used_cells_checks():
    for vertical in range(1, 21):
        for horizontal in range(1, 21):
            used = {(row + diagonal, column + diagonal)
                    for row in range(vertical) for column in range(horizontal)
                    for diagonal in range(3)}
            expected = {(row, column) for row in range(vertical + 2)
                        for column in range(horizontal + 2)
                        if -(horizontal - 1) <= row - column <= vertical - 1}
            assert used == expected
            assert (vertical + 2) * (horizontal + 2) - len(used) == 6
    return {'vertical_range': [1, 20], 'horizontal_range': [1, 20], 'unused_cells': 6}


def main():
    root = Path(__file__).resolve().parent
    source = root / 'a185858-bfile.txt'
    terms = {}
    for line in source.read_text().splitlines():
        if line.strip() and not line.startswith('#'):
            index, value = map(int, line.split())
            terms[index] = value
    assert sorted(terms) == list(range(1, 201))
    literal = {index: array_count(index + 2, 3) for index in range(1, 5)}
    extension = row_extension_counts(200)
    weights = [1, 3, 3, 1]
    four_state = weights[:]
    first, second = 1, 3
    normalized = {}
    for index in range(1, 201):
        value = first + second
        normalized[index] = value
        assert four_state == [first, second, second, first]
        assert extension[index] == 64 * sum(four_state) == 128 * value
        assert value == terms[index]
        if index in literal:
            assert literal[index] == extension[index]
        four_state = [weights[trace] * sum(four_state[other] for other in range(4) if other != trace) for trace in range(4)]
        first, second = first + 2 * second, 6 * first + 3 * second
    assert normalized[1] == 4 and normalized[2] == 22
    for index in range(1, 199):
        assert normalized[index + 2] == 4 * normalized[index + 1] + 9 * normalized[index]
    coefficients = {0: 0, **normalized}
    for degree in range(201):
        product = coefficients[degree]
        if degree >= 1:
            product -= 4 * coefficients[degree - 1]
        if degree >= 2:
            product -= 9 * coefficients[degree - 2]
        assert product == {1: 4, 2: 6}.get(degree, 0)
    minus_power = plus_power = (1, 0)
    for index in range(1, 201):
        minus_power = quadratic_product(minus_power, (2, -1))
        plus_power = quadratic_product(plus_power, (2, 1))
        minus_term = quadratic_product(minus_power, (-4, 1))
        plus_term = quadratic_product(plus_power, (4, 1))
        assert minus_term[0] + plus_term[0] == 0
        assert minus_term[1] + plus_term[1] == 3 * normalized[index]
    rectangular = {}
    for vertical, horizontal in [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)]:
        count = array_count(vertical + 2, horizontal + 2)
        assert count % 128 == 0
        value = count // 128
        rectangular[f'{vertical},{horizontal}'] = value
        if horizontal == 1:
            assert value == normalized[vertical]
        if vertical == 1:
            assert value == normalized[horizontal]
        if (vertical, horizontal) == (2, 2):
            assert value == 164
    result = {
        'status': 'pass',
        'arithmetic': 'exact integers',
        'literal_array_counts': literal,
        'row_extension_range': [1, 200],
        'four_state_and_two_state_range': [1, 200],
        'recurrence_index_range': [1, 198],
        'generating_function_product_degree_range': [0, 200],
        'radical_formula_range': [1, 200],
        'quadratic_arithmetic': 'Integer coefficient pairs represent u+v*sqrt(13), with sqrt(13)^2=13.',
        'published_table_terms_compared': 200,
        'published_table_url': 'https://oeis.org/A185858/b185858.txt',
        'published_table_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'rectangular_normalized_counts': rectangular,
        'first_ten_terms': [normalized[index] for index in range(1, 11)],
        'scope': 'Finite enumeration and recurrence checks; the all-length proof is in note.tex.',
        'width_four': width_four_checks(root),
        'rectangular_cell_identity': rectangular_used_cells_checks(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
