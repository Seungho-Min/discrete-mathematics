

""" 기능 1 행렬 입력 기능 """
def get_matrix_from_user():
    print("역행렬을 계산할 n x n 행렬을 생성합니다.")
    
    # n 값 입력받기 (정수가 아니면 다시 입력)
    while True:
        try:
            n_size = int(input("행렬의 크기 n을 입력하세요: "))
            if n_size > 0:
                break
            else:
                print(">> 오류: n은 1 이상의 정수여야 합니다.")
        except ValueError:
            print(">> 오류: 숫자를 입력해주세요!")

    # n x n 행렬 원소 입력받기
    matrix = []
    print(f"\n이제 {n_size} x {n_size} 행렬의 원소를 행 단위로 입력합니다.")
    print("(각 숫자는 띄어쓰기로 구분해주세요. 예: 1 2 3)")
    
    for i in range(n_size):
        while True:
            try:
                row_input = input(f"   {i+1}번째 행 입력: ")
                row = [float(x) for x in row_input.split()]
                # 입력된 원소 개수가 n과 맞는지 확인
                if len(row) == n_size:
                    matrix.append(row)
                    break
                else:
                    print(f">> 오류: 원소 {n_size}개를 정확히 입력해주세요.")
            except ValueError:
                print(">> 오류: 숫자 형식으로 올바르게 입력해주세요.")
    return matrix

""" 기능 2 행렬식을 이용하여 역행렬 계산"""
def get_minor_matrix(matrix, r, c):
    # 행렬에서 특정 행(r)과 열(c)을 제거한 소행렬(minor matrix)을 반환
    return [row[:c] + row[c+1:] for row in (matrix[:r] + matrix[r+1:])]

def calculate_determinant(matrix):
    # 재귀적으로 행렬식(determinant)을 계산하는 함수
    if len(matrix) == 1:
        return matrix[0][0]
    
    if len(matrix) == 2:
        det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        return det

    determinant = 0
    for j in range(len(matrix)):
        sign = (-1) ** j
        sub_determinant = calculate_determinant(get_minor_matrix(matrix, 0, j))
        determinant += sign * matrix[0][j] * sub_determinant
    return determinant

def get_inverse_by_determinant(matrix):
    # 1단계: 행렬식(determinant) 계산
    det = calculate_determinant(matrix)

    # 행렬식이 0이면 역행렬이 존재하지 않으므로 None 반환
    if det == 0:
        return None

    # 2단계: 여인수 행렬 계산
    n = len(matrix)
    cofactor_matrix = []
    for r in range(n):
        cofactor_row = []
        for c in range(n):
            sign = (-1) ** (r + c)
            minor_det = calculate_determinant(get_minor_matrix(matrix, r, c))
            cofactor_row.append(sign * minor_det)
        cofactor_matrix.append(cofactor_row)

    # 3단계: 수반 행렬(Adjugate Matrix) 계산
    adjugate_matrix = list(map(list, zip(*cofactor_matrix)))

    # 4단계: 역행렬 계산
    inverse_matrix = []
    for r in range(n):
        row = [elem / det for elem in adjugate_matrix[r]]
        inverse_matrix.append(row)

    return inverse_matrix

""" 기능 3 가우스-조던 소거법을 이용하여 역행렬 계산 """
def get_inverse_by_gauss_jordan(matrix):
    n = len(matrix)
    mat = [row[:] for row in matrix]
    identity = [[float(i == j) for i in range(n)] for j in range(n)]

    for i in range(n):
        if mat[i][i] == 0:
            for k in range(i + 1, n):
                if mat[k][i] != 0:
                    mat[i], mat[k] = mat[k], mat[i]
                    identity[i], identity[k] = identity[k], identity[i]
                    break
            else:
                return None

        divisor = mat[i][i]
        for j in range(i, n):
            mat[i][j] /= divisor
        for j in range(n):
            identity[i][j] /= divisor

        for j in range(n):
            if i != j:
                multiplier = mat[j][i]
                for k in range(i, n):
                    mat[j][k] -= multiplier * mat[i][k]
                for k in range(n):
                    identity[j][k] -= multiplier * identity[i][k]
    
    return identity

""" 기능 4 결과 출력 및 비교 기능 """
def print_matrix(matrix):
    if matrix is None:
        print(">> 역행렬이 존재하지 않습니다 (행렬식이 0입니다).")
    else:
        for row in matrix:
            print("  ".join(f"{elem:9.4f}" for elem in row))


def compare_results(mat1, mat2):
    """ 두 행렬이 같은지 비교하는 함수. 부동소수점 오차를 고려함 """
    if mat1 is None and mat2 is None:
        return True 
    if mat1 is None or mat2 is None:
        return False

    # 각 원소를 비교하되, 미세한 오차는 허용 (tolerance)
    tolerance = 1e-9
    for r in range(len(mat1)):
        for c in range(len(mat1[0])):
            if abs(mat1[r][c] - mat2[r][c]) > tolerance:
                return False # 오차 범위를 넘어서면 다른 행렬로 판단
    return True

""" 추가 기능: 선형 연립 방정식 Ax = b 풀이 """
def solve_linear_system(inverse_matrix):
    n = len(inverse_matrix)
    print("\n[추가 기능] 계산된 역행렬을 이용해 Ax=b 선형 방정식을 풉니다.")
    
    while True:
        try:
            print(f"방정식 Ax=b의 벡터 b (원소 {n}개)를 공백으로 구분해 입력하세요.")
            b_input = input(">> b 입력: ").split()
            if len(b_input) != n:
                print(f">> 오류: 원소를 정확히 {n}개 입력해야 합니다.")
                continue
            b = [float(val) for val in b_input]
            break
        except ValueError:
            print(">> 오류: 숫자 형식으로 올바르게 입력해주세요.")

    x = [0] * n
    for i in range(n):
        for j in range(n):
            x[i] += inverse_matrix[i][j] * b[j]

    print("\n--- 방정식의 해 x ---")
    for i in range(len(x)):
        print(f"  x{i+1} = {x[i]:.4f}")

if __name__ == "__main__":
    
    # 1. 행렬 입력
    A = get_matrix_from_user()
    print("\n[입력된 원본 행렬]")
    print_matrix(A)

    # 2. 행렬식을 이용한 계산 및 출력
    print("\n" + "=" * 50)
    print(" 방법 1: 행렬식과 수반행렬을 이용한 역행렬 계산")
    print("=" * 50)
    inverse_A_det = get_inverse_by_determinant(A)
    print_matrix(inverse_A_det)

    # 3. 가우스-조던 소거법을 이용한 계산 및 출력
    print("\n" + "=" * 50)
    print(" 방법 2: 가우스-조던 소거법을 이용한 역행렬 계산")
    print("=" * 50)
    inverse_A_gj = get_inverse_by_gauss_jordan(A)
    print_matrix(inverse_A_gj)

    # 4. 두 결과 비교
    print("\n" + "=" * 50)
    print("                  최종 결과 비교")
    print("=" * 50)
    are_same = compare_results(inverse_A_det, inverse_A_gj)
    if are_same:
        print(">> 결론: 두 가지 방법으로 계산한 역행렬의 결과는 동일합니다. ✅")
    else:
        print(">> 결론: 두 가지 방법으로 계산한 역행렬의 결과가 다릅니다. ❌")
    print("=" * 50)

    # 5. 추가 기능 실행
    if inverse_A_det is not None:
        solve_q = input("\n>> 추가 기능: 이 역행렬로 Ax=b 문제를 푸시겠습니까? (y/n): ").lower()
        if solve_q == 'y':
            solve_linear_system(inverse_A_det)
            print("=" * 50)
        else:
            print("\n>> 프로그램을 종료합니다.")