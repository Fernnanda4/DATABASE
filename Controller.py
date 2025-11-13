import sqlite3 as sql

def createDB():
    conn = sql.connect("Arriendo_maquinaria.db")
    conn.commit()
    conn.close()

def createTable():
    conn = sql.connect("Arriendo_maquinaria.db")
    cursor = conn.cursor()

    # 🔥 Borrar la tabla anterior (solo una vez)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Arriendo_maquinaria (
            ID_maquinaria INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_maquina TEXT CHECK(tipo_maquina IN ('camión', 'microexcavadora')) NOT NULL,
            nombre_cliente TEXT NOT NULL,
            correo TEXT NOT NULL,
            telefono TEXT NOT NULL,
            Fecha TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def insertRow(tipo_maquina, nombre_cliente, correo, telefono, Fecha):
    conn = sql.connect("Arriendo_maquinaria.db")
    cursor = conn.cursor()
    instruccion = """
        INSERT INTO Arriendo_maquinaria (tipo_maquina, nombre_cliente, correo, telefono, Fecha)
        VALUES (?, ?, ?, ?, ?)
    """
    cursor.execute(instruccion, (tipo_maquina, nombre_cliente, correo, telefono, Fecha))
    conn.commit()
    conn.close()

def getAllRows():
    conn = sql.connect("Arriendo_maquinaria.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Arriendo_maquinaria")
    datos = cursor.fetchall()
    conn.close()
    return datos



if __name__ == "__main__":
    createDB()
    createTable()

    print("=== Ingreso de nueva maquinaria ===")

    while True:
        tipo = input("Tipo de máquina (camión/microexcavadora): ").strip().lower()
        while tipo not in ["camión", "microexcavadora"]:
            print("⚠️ Tipo inválido. Debe ser 'camión' o 'microexcavadora'.")
            tipo = input("Tipo de máquina (camión/microexcavadora): ").strip().lower()

        nombre = input("Nombre del cliente: ").strip()
        correo = input("Correo electrónico: ").strip()
        telefono = input("Número de teléfono: ").strip()
        Fecha = input("Fecha de solicitud: ").strip()

        insertRow(tipo, nombre, correo, telefono, Fecha)
        print("✅ Registro agregado correctamente.\n")

        continuar = input("¿Deseas agregar otro registro? (si/no): ").strip().lower()
        if continuar != "si":
            print("Finalizando programa. Los datos fueron guardados correctamente.")
            break
