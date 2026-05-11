import pyodbc

# ============================================================
# Declarar variables de Conexion
# ============================================================
name_server      = 'MSI'
database         = 'ProyectoIntegrador'
controlador_odbc = 'ODBC Driver 17 for SQL Server'

# ============================================================
# Crear Cadena de Conexion (Windows Authentication)
# ============================================================
connection_string = (
    f'DRIVER={{{controlador_odbc}}};'
    f'SERVER={name_server};'
    f'DATABASE={database};'
    f'Trusted_Connection=yes;'
    f'TrustServerCertificate=yes;'
)

# ============================================================
# FUNCION: Mostrar menu
# ============================================================
def mostrar_opciones_crud():
    print("\n\t****************************")
    print("\t** SISTEMA CRUD ESTUDIANTES **")
    print("\t****************************")
    print("\tTabla: Estudiantes\n")
    print("\t1. Insertar estudiante")
    print("\t2. Consultar estudiantes")
    print("\t3. Actualizar estudiante")
    print("\t4. Eliminar estudiante")
    print("\t5. Salir\n")

# ============================================================
# FUNCION: Consultar registros
# ============================================================
def consultar_registros(conexion):
    try:
        print("\n\t\tCONSULTA DE ESTUDIANTES:\n")
        cursor = conexion.cursor()
        cursor.execute("EXEC sp_ConsultarEstudiantes")
        records = cursor.fetchall()
        if not records:
            print("\tNo hay estudiantes registrados.")
        else:
            print(f"\t{'Cedula':<12} {'Apellido':<20} {'Nombre':<20} {'Correo':<25} {'Carrera':<25}")
            print("\t" + "-" * 100)
            for r in records:
                print(f"\t{r.CedulaEstudiante:<12} {r.ApellidoEstudiante:<20} {r.NombreEstudiante:<20} {r.CorreoEstudiante:<25} {r.CarreraEstudiante:<25}")
    except Exception as e:
        print("\n\tError al consultar:\n", e)
    finally:
        print("\n\tProceso Consulta Finalizado.")

# ============================================================
# FUNCION: Insertar registro
# ============================================================
def insertar_registros(conexion):
    try:
        print("\n\t\tINSERTAR ESTUDIANTE:\n")
        cedula   = input("\tCedula        : ")
        apellido = input("\tApellido      : ")
        nombre   = input("\tNombre        : ")
        correo   = input("\tCorreo        : ")
        carrera  = input("\tCarrera       : ")
        cursor = conexion.cursor()
        cursor.execute("EXEC sp_InsertarEstudiante ?, ?, ?, ?, ?",
                       cedula, apellido, nombre, correo, carrera)
        conexion.commit()
        print("\n\tEstudiante insertado correctamente.")
    except Exception as e:
        print("\n\tError al insertar:\n", e)
    finally:
        print("\n\tProceso Insercion Finalizado.")

# ============================================================
# FUNCION: Actualizar registro
# ============================================================
def actualizar_registros(conexion):
    try:
        print("\n\t\tACTUALIZAR ESTUDIANTE:\n")
        cedula   = input("\tCedula del estudiante a actualizar : ")
        apellido = input("\tNuevo apellido                     : ")
        nombre   = input("\tNuevo nombre                       : ")
        correo   = input("\tNuevo correo                       : ")
        carrera  = input("\tNueva carrera                      : ")
        cursor = conexion.cursor()
        cursor.execute("EXEC sp_ActualizarEstudiante ?, ?, ?, ?, ?",
                       cedula, apellido, nombre, correo, carrera)
        conexion.commit()
        if cursor.rowcount == 0:
            print(f"\n\tNo se encontro el estudiante con cedula {cedula}.")
        else:
            print("\n\tEstudiante actualizado correctamente.")
    except Exception as e:
        print("\n\tError al actualizar:\n", e)
    finally:
        print("\n\tProceso Actualizacion Finalizado.")

# ============================================================
# FUNCION: Eliminar registro
# ============================================================
def eliminar_registros(conexion):
    try:
        print("\n\t\tELIMINAR ESTUDIANTE:\n")
        cedula = input("\tCedula del estudiante a eliminar : ")
        cursor = conexion.cursor()
        cursor.execute("EXEC sp_EliminarEstudiante ?", cedula)
        conexion.commit()
        if cursor.rowcount == 0:
            print(f"\n\tNo se encontro el estudiante con cedula {cedula}.")
        else:
            print("\n\tEstudiante eliminado correctamente.")
    except Exception as e:
        print("\n\tError al eliminar:\n", e)
    finally:
        print("\n\tProceso Eliminacion Finalizado.")

# ============================================================
# INICIO - Programa principal
# ============================================================
try:
    conexion = pyodbc.connect(connection_string)
    print("\n\tConexion exitosa a SQL Server.")

except Exception as e:
    print("\n\tOcurrio un error al conectar a SQL Server:\n\n", e)

else:
    while True:
        mostrar_opciones_crud()
        opcion = input("\tSeleccione una opcion 1-5:\t")

        if opcion == '1':
            insertar_registros(conexion)
        elif opcion == '2':
            consultar_registros(conexion)
        elif opcion == '3':
            actualizar_registros(conexion)
        elif opcion == '4':
            eliminar_registros(conexion)
        elif opcion == '5':
            print("\n\tSaliendo del programa...\n")
            break
        else:
            print("\n\tOpcion no valida. Intente nuevamente.")

finally:
    print("\tConexion Cerrada.\n")