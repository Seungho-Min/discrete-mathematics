# 집합 A의 크기 (A = {1, 2, 3, 4, 5})
N_SIZE = 5

def print_matrix(matrix):
    """
    행렬 출력 함수
    """
    if not matrix:
        print(" (행렬이 비어있습니다)")
        return
        
    print("   | 1  2  3  4  5")
    print("--------------------")
    for i in range(len(matrix)):
        row_str = "  ".join(f"{int(elem)}" for elem in matrix[i])
        print(f" {i+1} | {row_str}")
    print("-" * 20)

def get_relation_matrix():
    """
    관계 행렬 입력 받아 반환
    """
    print(f"집합 A = {{1, 2, 3, 4, 5}}에 대한 {N_SIZE}x{N_SIZE} 관계 행렬을 입력합니다.")
    print("각 원소는 0 또는 1이며, 공백으로 구분해주세요. (예: 1 0 1 0 0)")
    
    matrix = []
    for i in range(N_SIZE):
        while True:
            try:
                row_input = input(f"   {i+1}번째 행 입력: ")
                row = [int(x) for x in row_input.split()]
                
                # 입력 개수 확인
                if len(row) != N_SIZE:
                    print(f">> 오류: 원소를 정확히 {N_SIZE}개 입력해야 합니다.")
                    continue
                
                # 0 OR 1인지 확인
                if not all(val == 0 or val == 1 for val in row):
                    print(">> 오류: 원소는 0 또는 1이어야 합니다.")
                    continue
                    
                matrix.append(row)
                break
            except ValueError:
                print(">> 오류: 숫자 형식으로 올바르게 입력해주세요.")
            except Exception as e:
                print(f">> 알 수 없는 오류 발생: {e}")
                
    return matrix

def is_reflective(R):
    """
    반사 관계 판단
    - 조건: 모든 i에 대해 R[i][i] == 1
    """
    for i in range(N_SIZE):
        if R[i][i] == 0:
            return False
    return True

def is_symmetric(R):
    """
    대칭 관계 판단
    - 조건: 모든 i, j에 대해 R[i][j] == R[j][i]
    """
    for i in range(N_SIZE):
        for j in range(i + 1, N_SIZE):
            if R[i][j] != R[j][i]:
                return False
    return True

def is_transitive(R):
    """
    추이 관계 판단
    - 조건: 모든 i, j, k에 대해 (R[i][j] == 1 이고 R[j][k] == 1) 이면 R[i][k] == 1
    """
    for i in range(N_SIZE):
        for j in range(N_SIZE):
            for k in range(N_SIZE):
                # (i,j) 관계가 있고 (j,k) 관계가 있는데, (i,k) 관계가 없으면 False
                if R[i][j] == 1 and R[j][k] == 1 and R[i][k] == 0:
                    return False
    return True

def find_equivalence_classes(R):
    """
    동치류 출력
    집합 A의 원소 {1, 2, 3, 4, 5} 기준으로 출력합니다.
    """
    print("\n--- 동치류(Equivalence Classes) ---")
    elements = list(range(1, N_SIZE + 1)) 
    visited = [False] * N_SIZE
    
    all_classes = []
    
    for i in range(N_SIZE):
        if visited[i]:
            continue
            
        current_class = set()
        
        for j in range(N_SIZE):
            if R[i][j] == 1:
                current_class.add(elements[j])
                visited[j] = True
                
        all_classes.append(current_class)
    
    for i, class_set in enumerate(all_classes):
        print(f" Class {i+1}: {sorted(list(class_set))}")
    print("-" * 20)

def reflective_closure(R):
    """
    반사 폐포 계산
    """
    # 원본을 수정하지 않기 위해 깊은 복사 (리스트 컴프리헨션 사용)
    R_closed = [row[:] for row in R]
    
    for i in range(N_SIZE):
        R_closed[i][i] = 1 # 대각 원소를 1로 강제
        
    return R_closed

def symmetric_closure(R):
    """
    대칭 폐포 계산
    """
    R_closed = [row[:] for row in R]
    
    for i in range(N_SIZE):
        for j in range(i + 1, N_SIZE):
            # (i,j) 관계가 있거나 (j,i) 관계가 있으면, 둘 다 관계가 있도록 설정
            if R_closed[i][j] == 1 or R_closed[j][i] == 1:
                R_closed[i][j] = 1
                R_closed[j][i] = 1
                
    return R_closed

def transitive_closure(R):
    """
    추이 폐포 계산
    """
    R_closed = [row[:] for row in R]
    
    # Warshall Algorithm
    # k: 중간 정점
    for k in range(N_SIZE):
        # i: 시작 정점
        for i in range(N_SIZE):
            # j: 끝 정점
            for j in range(N_SIZE):
                # (i,k) 경로와 (k,j) 경로가 모두 존재하면
                # (i,j) 경로를 추가 (또는 이미 있으면 유지)
                # R[i][j] = R[i][j] OR (R[i][k] AND R[k][j])
                R_closed[i][j] = R_closed[i][j] or (R_closed[i][k] and R_closed[k][j])
                
    return R_closed

def is_antisymmetric(R):
    """
    추가 기능 : 반대칭 관계 판별
    """
    for i in range(N_SIZE):
        for j in range(i + 1, N_SIZE):
            # i != j 인 경우, (i,j)와 (j,i)가 동시에 1이면 반대칭이 아님
            if R[i][j] == 1 and R[j][i] == 1:
                return False
    return True

if __name__ == "__main__":
    
    # 1. 관계 행렬 입력
    R_original = get_relation_matrix()
    print("\n[입력된 원본 행렬 (R)]")
    print_matrix(R_original)
    
    # 2. 동치 관계 판별
    is_ref = is_reflective(R_original)
    is_sym = is_symmetric(R_original)
    is_trans = is_transitive(R_original)
    
    print("\n[원본 행렬 R 판별 결과]")
    print(f" 1. 반사 관계 (Reflective)  : {is_ref}")
    print(f" 2. 대칭 관계 (Symmetric)  : {is_sym}")
    print(f" 3. 추이 관계 (Transitive) : {is_trans}")
    
    is_equivalence = is_ref and is_sym and is_trans
    
    if is_equivalence:
        print("\n>> 결론: '동치 관계'입니다.")
        # 3. 동치류 출력 (동치 관계일 경우)
        find_equivalence_classes(R_original)
    else:
        print("\n>> 결론: '동치 관계'가 아닙니다.")
        
        # 4. 폐포 구현 기능
        R_current = [row[:] for row in R_original]
        
        # 4-1. 반사 폐포
        if not is_ref:
            R_r = reflective_closure(R_current)
            print("\n[변환 후: r(R)]")
            print_matrix(R_r)
            R_current = R_r
            
        # 4-2. 대칭 폐포
        if not is_sym:
            R_s = symmetric_closure(R_current)
            print("\n[변환 후: s(r(R))]")
            print_matrix(R_s)
            R_current = R_s
            
        # 4-3. 추이 폐포 (Warshall Algorithm)
        if not is_trans:
            R_t = transitive_closure(R_current)
            print("\n[변환 후: t(s(r(R)))]")
            print_matrix(R_t)
            R_current = R_t
            
        # 4-4. 최종 동치 폐포(Equivalence Closure) 판별
        print("\n[최종 폐포 행렬 R* 판별 결과]")
        R_star = R_current
        
        final_ref = is_reflective(R_star)
        final_sym = is_symmetric(R_star)
        final_trans = is_transitive(R_star)
        
        print(f" 1. 반사 관계 (Reflective)  : {final_ref}")
        print(f" 2. 대칭 관계 (Symmetric)  : {final_sym}")
        print(f" 3. 추이 관계 (Transitive) : {final_trans}")
        
        if final_ref and final_sym and final_trans:
            print("\n>> 결론: 최종 폐포 행렬 R*은 '동치 관계'입니다.")
            find_equivalence_classes(R_star)
        else:
            print("\n>> [오류] 폐포 계산 후에도 동치 관계가 아닙니다.")

    # 5. [추가 기능] 부분 순서 관계 판별
    print("\n[추가 기능: 부분 순서 관계 판별 결과]")
    is_anti_sym = is_antisymmetric(R_original)
    
    print(f" 1. 반사 관계 (Reflective)  : {is_ref}")
    print(f" 2. 반대칭 관계 (Antisymmetric) : {is_anti_sym}")
    print(f" 3. 추이 관계 (Transitive) : {is_trans}")
    
    if is_ref and is_anti_sym and is_trans:
        print("\n>> 결론: 원본 행렬 R은 '부분 순서 관계'입니다.")
    else:
        print("\n>> 결론: 원본 행렬 R은 '부분 순서 관계'가 아닙니다.")