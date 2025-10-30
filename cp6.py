# Julia Queiroz de Oliveira / RM: 561583
import oracledb

def conectar():
    try:
        conn = oracledb.connect(
            user="RM561583",
            password="060606",
            dsn="oracle.fiap.com.br:1521/ORCL"
        )
        cur = conn.cursor()
        return conn, cur
    except Exception as e:
        print("Erro de conexão:", e)
        raise SystemExit

def criar_tabela_basica(cur, conn):
    cur.execute("""
        BEGIN
            EXECUTE IMMEDIATE '
                CREATE TABLE CONTA (
                    NUM_CONTA   NUMBER PRIMARY KEY,
                    NM_CLIENTE  VARCHAR2(60) NOT NULL,
                    SALDO       NUMBER(12,2) DEFAULT 0 NOT NULL
                )';
       
    """)
    conn.commit()

def mostrar_menu():
    print("\n<TEMA>")
    print("0 - Sair")
    print("1 - Cadastrar <tema>")
    print("2 - Pesquisar <tema>")
    print("3 - Listar Registros <tema>")
    print("   a - Todos")
    print("   b - <Pesquisar por parte da String e listar>")
    print("   c - <Pesquisar por um campo numérico e listar>")
    print("")
    print("4 - Editar Registros <tema>")
    print("5 - Apagar registros <tema>")

def cadastrar(cur, conn):
    n = int(input("Número da conta: "))
    nome = input("Nome do cliente: ").strip()
    saldo = float(input("Saldo: ").replace(",", "."))
    cur.execute(
        "INSERT INTO CONTA (NUM_CONTA, NM_CLIENTE, SALDO) VALUES (:n,:nm,:s)",
        {"n": n, "nm": nome, "s": saldo}
    )
    conn.commit()
    print("Cadastrado.")

def pesquisar(cur):
    n = int(input("Número da conta: "))
    cur.execute("""
        SELECT NUM_CONTA, NM_CLIENTE, SALDO
        FROM CONTA
        WHERE NUM_CONTA = :n
    """, {"n": n})
    r = cur.fetchone()
    if r:
        print(f"NUM_CONTA: {r[0]}\nNM_CLIENTE: {r[1]}\nSALDO: {r[2]}")
    else:
        print("Não encontrado.")

def listar_todos(cur):
    cur.execute("""
        SELECT NUM_CONTA, NM_CLIENTE, SALDO
        FROM CONTA
        ORDER BY NUM_CONTA
    """)
    rows = cur.fetchall()
    if not rows:
        print("Nenhum registro.")
    for r in rows:
        print(f"NUM_CONTA: {r[0]} | NM_CLIENTE: {r[1]} | SALDO: {r[2]}")

def listar_por_string(cur):
    termo = input("Parte do nome: ").strip()
    cur.execute("""
        SELECT NUM_CONTA, NM_CLIENTE, SALDO
        FROM CONTA
        WHERE UPPER(NM_CLIENTE) LIKE UPPER(:p)
        ORDER BY NM_CLIENTE
    """, {"p": f"%{termo}%"})
    rows = cur.fetchall()
    if not rows:
        print("Nenhum registro.")
    for r in rows:
        print(f"NUM_CONTA: {r[0]} | NM_CLIENTE: {r[1]} | SALDO: {r[2]}")

def listar_por_num(cur):
    print("Operadores: >=  >  <=  <  =  !=")
    op = input("Operador: ").strip()
    if op == "!=":
        op = "<>"
    valor = float(input("Valor para SALDO: ").replace(",", "."))
    sql = f"""
        SELECT NUM_CONTA, NM_CLIENTE, SALDO
        FROM CONTA
        WHERE SALDO {op} :v
        ORDER BY SALDO
    """
    cur.execute(sql, {"v": valor})
    rows = cur.fetchall()
    if not rows:
        print("Nenhum registro.")
    for r in rows:
        print(f"NUM_CONTA: {r[0]} | NM_CLIENTE: {r[1]} | SALDO: {r[2]}")

def submenu_listar(cur):
    print("\n3 - Listar Registros <tema>")
    print("   a - Todos")
    print("   b - <Pesquisar por parte da String e listar>")
    print("   c - <Pesquisar por um campo numérico e listar>")
    sub = input("\nEscolha: ").strip().lower()
    if sub == "a":
        listar_todos(cur)
    elif sub == "b":
        listar_por_string(cur)
    elif sub == "c":
        listar_por_num(cur)
    else:
        print("Opção inválida.")

def editar(cur, conn):
    n = int(input("Número da conta: "))
    nome = input("Novo nome: ").strip()
    saldo = float(input("Novo saldo: ").replace(",", "."))
    cur.execute("""
        UPDATE CONTA
        SET NM_CLIENTE = :nm, SALDO = :s
        WHERE NUM_CONTA = :n
    """, {"nm": nome, "s": saldo, "n": n})
    conn.commit()
    print("Atualizado.")

def apagar(cur, conn):
    n = int(input("Número da conta: "))
    cur.execute("DELETE FROM CONTA WHERE NUM_CONTA = :n", {"n": n})
    conn.commit()
    print("Apagado.")

# ------------------- FLUXO PRINCIPAL -------------------
conn, cur = conectar()
criar_tabela_basica(cur, conn)

while True:
    mostrar_menu()
    escolha = input("\nEscolha: ").strip().lower()

    if escolha == "0":
        break
    elif escolha == "1":
        cadastrar(cur, conn)
    elif escolha == "2":
        pesquisar(cur)
    elif escolha == "3":
        submenu_listar(cur)
    elif escolha == "4":
        editar(cur, conn)
    elif escolha == "5":
        apagar(cur, conn)
    else:
        print("Opção inválida.")

cur.close()
conn.close()
