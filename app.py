import streamlit as st
import pandas as pd

# =====================================
# CONFIGURACIÓN GENERAL
# =====================================

st.set_page_config(
    page_title="Calculadora Estadística",
    page_icon="📊",
    layout="wide"
)

# =====================================
# ESTILOS
# =====================================

st.markdown("""
<style>

/* Fondo */
.stApp {
    background-color: #fff8fb;
}

/* Todo el texto negro */
html,
body,
p,
span,
label,
div,
h1,
h2,
h3,
h4,
h5,
h6 {
    color: black !important;
}

/* Radios */
div[role="radiogroup"] label {
    color: black !important;
    font-weight: bold;
}

/* Inputs */
.stNumberInput label,
.stTextArea label,
.stSelectbox label,
.stRadio label,
.stTextInput label {
    color: black !important;
    font-weight: bold;
}

/* Texto dentro de inputs */
input,
textarea {
    color: black !important;
}

/* Métricas */
[data-testid="stMetricValue"] {
    color: black !important;
}

[data-testid="stMetricLabel"] {
    color: black !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    color: black !important;
}

/* Alertas */
.stAlert {
    color: black !important;
}

/* Tarjeta */
.tarjeta {
    background-color: white;
    padding: 35px;
    border-radius: 25px;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.12);
}

/* Título principal */
.titulo-principal {
    text-align: center;
    color: #d81b60 !important;
    font-size: 55px;
    font-weight: bold;
}

/* Subtítulo */
.subtitulo {
    text-align: center;
    color: black !important;
    font-size: 20px;
}

/* Botones */
.stButton > button {
    width: 100%;
    height: 60px;
    border-radius: 15px;
    border: none;
    font-size: 18px;
    font-weight: bold;
    background-color: #f8bbd0;
    color: black !important;
}

/* Hover */
.stButton > button:hover {
    background-color: #f48fb1;
    color: black !important;
}
/* =========================================
INPUTS Y CAJAS DE TEXTO
========================================= */

/* Fondo de inputs */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {

    background-color: #ffe6f2 !important;
    color: black !important;

    border: 2px solid #ffb6d9 !important;

    border-radius: 10px !important;

    font-weight: bold !important;
}

/* Texto placeholder */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {

    color: #666666 !important;
}

/* Fondo exterior */
.stTextInput,
.stNumberInput,
.stTextArea {

    background-color: transparent !important;
}

/* Radio buttons */
.stRadio label {

    color: black !important;
    font-weight: bold !important;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
[data-testid="stMarkdownContainer"] {
    color: black !important;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SESSION STATE
# =====================================

if "pagina" not in st.session_state:
    st.session_state.pagina = "inicio"

if "resultado" not in st.session_state:
    st.session_state.resultado = None

# =====================================
# FUNCIONES
# =====================================

def construir_tabla(xi, fi):

    total = sum(fi)

    Fi = []
    acumulado = 0

    for f in fi:
        acumulado += f
        Fi.append(acumulado)

    hi = [round(f / total, 3) for f in fi]

    Hi = []

    acumulado_hi = 0

    for h in hi:
        acumulado_hi += h
        Hi.append(round(acumulado_hi, 3))

    porcentaje = [round(h * 100, 3) for h in hi]

    sectores = [round(h * 360, 3) for h in hi]

    import pandas as pd

    tabla = pd.DataFrame({
        "xi": xi,
        "fi": fi,
        "Fi": Fi,
        "hi": hi,
        "Hi": Hi,
        "%": porcentaje,
        "Sectores": sectores
    })

    return tabla

# =====================================
# MENÚ PRINCIPAL
# =====================================

if st.session_state.pagina == "inicio":

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.markdown("""
        <div class="tarjeta">

        <div class="titulo-principal">
        📊 CALCULADORA ESTADÍSTICA
        </div>

        <br>

        <div class="subtitulo">
        Resuelve tablas de frecuencia automáticamente
        </div>

        </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.write("")

        st.subheader("¿Qué desea hacer?")

        if st.button("📘 Datos simples"):
            st.session_state.pagina = "simples"
            st.rerun()

        st.write("")

        if st.button("📗 Datos agrupados"):
            st.session_state.pagina = "agrupados"
            st.rerun()
# =====================================
# PÁGINA DATOS SIMPLES
# =====================================

elif st.session_state.pagina == "simples":

    if st.button("⬅ Volver al menú"):
        st.session_state.pagina = "inicio"
        st.rerun()

    st.title("📘 DATOS SIMPLES")

    metodo = st.radio(
        "Método de ingreso",
        ["Inserte", "Copie las variables"]
    )

    # =====================================
    # INSERTAR TABLA
    # =====================================

    if metodo == "Inserte":

        filas = st.number_input(
            "Número de filas",
            min_value=1,
            step=1,
            value=5
        )

        xi = []
        fi = []

        st.subheader("Ingrese los datos")

        for i in range(filas):

            c1, c2 = st.columns(2)

            with c1:
                valor_x = st.number_input(
                    f"xi {i+1}",
                    key=f"x{i}"
                )

            with c2:
                valor_f = st.number_input(
                    f"fi {i+1}",
                    min_value=0,
                    step=1,
                    key=f"f{i}"
                )

            xi.append(int(valor_x))
            fi.append(int(valor_f))

        total_usuario = st.number_input(
            "Total de variables",
            min_value=0,
            step=1
        )

        if st.button("🧮 Calcular"):

            tabla = construir_tabla(xi, fi)

            st.session_state.resultado = {
                "tabla": tabla,
                "total_usuario": total_usuario
            }

            st.session_state.pagina = "resultado"
            st.rerun()

    # =====================================
    # COPIAR VARIABLES
    # =====================================

    else:

        texto = st.text_area(
            "Pegue aquí las variables",
            height=200
        )

        total_usuario = st.number_input(
            "Total de variables",
            min_value=0,
            step=1
        )

        if st.button("🧮 Calcular"):

            texto = texto.replace(",", " ")

            numeros = [
                int(x)
                for x in texto.split()
                if x.strip()
            ]

            if len(numeros) == 0:

                st.error("No hay datos.")

            else:

                frecuencia = {}

                for n in numeros:
                    frecuencia[n] = frecuencia.get(n, 0) + 1

                xi = sorted(frecuencia.keys())

                fi = [
                    frecuencia[x]
                    for x in xi
                ]

                tabla = construir_tabla(xi, fi)

                st.session_state.resultado = {
                    "tabla": tabla,
                    "total_usuario": total_usuario
                }

                st.session_state.pagina = "resultado"
                st.rerun()
# =====================================
# DATOS AGRUPADOS
# =====================================

elif st.session_state.pagina == "agrupados":

    # BOTÓN VOLVER
    if st.button("⬅ Volver al menú"):

        st.session_state.pagina = "inicio"
        st.rerun()

    st.write("")

    # TÍTULO
    st.title("📗 DATOS AGRUPADOS")

    st.write(
        "Trabaja con intervalos y distribuciones de frecuencia."
    )

    st.write("")
    st.write("")

    # =====================================
    # MÉTODO
    # =====================================

    metodo = st.radio(
        "Método de ingreso",
        ["Inserte", "Copie las variables"],
        key="metodo_agrupados"
    )

    st.write("")

    # =====================================
    # INSERTAR
    # =====================================

    if metodo == "Inserte":

        st.subheader("📥 Ingrese los intervalos")

        st.info("""
Puede escribir los intervalos de 3 maneras:

• [5-10)
• 5-10
• 5,10

El límite izquierdo se incluye.
El límite derecho NO se incluye.
""")

        cantidad = st.number_input(
            "Cantidad de filas",
            min_value=1,
            value=5,
            step=1,
            key="cantidad_agrupados"
        )

        st.write("")

        intervalos = []
        xis = []

        for i in range(cantidad):

            col1, col2 = st.columns(2)

            with col1:

                intervalo = st.text_input(
                    f"Intervalo {i+1}",
                    key=f"intervalo_agrupado_{i}"
                )

            with col2:

                xi = st.number_input(
                    f"xi {i+1}",
                    key=f"xi_agrupado_{i}",
                    step=1.0
                )

            intervalos.append(intervalo)
            xis.append(xi)

        st.write("")

        variables = st.text_area(
            "📌 Variables del ejercicio",
            placeholder="Ejemplo: 5 6 7 8 9 10 11",
            key="variables_agrupadas"
        )

        st.write("")

        total_variables = st.number_input(
            "🔢 Total de variables",
            min_value=1,
            step=1,
            key="total_agrupados"
        )

        st.write("")

        if st.button(
            "✅ Verificar datos",
            key="verificar_agrupados"
        ):


            errores = []

            for intervalo in intervalos:

                if intervalo.strip() == "":
                    continue

                try:

                    texto = intervalo.replace("[", "")
                    texto = texto.replace(")", "")
                    texto = texto.replace("]", "")

                    if "-" in texto:

                        partes = texto.split("-")

                    elif "," in texto:

                        partes = texto.split(",")

                    else:

                        errores.append(
                            f"❌ Intervalo inválido: {intervalo}"
                        )

                        continue

                    a = float(partes[0])
                    b = float(partes[1])

                    if a >= b:

                        errores.append(
                            f"❌ El intervalo {intervalo} es inválido."
                        )

                except:

                    errores.append(
                        f"❌ Error leyendo: {intervalo}"
                    )

            if errores:

                for error in errores:

                    st.error(error)

            else:

                st.success("✅ Datos válidos.")
        st.button(
            "📋 Generar tabla de frecuencia",
            key="tabla_insertar"
        )

    # =====================================
    # COPIAR VARIABLES
    # =====================================

    else:

        st.subheader("📥 Copie los datos")

        st.info("""
Pegue todas las variables del ejercicio.

Ejemplo:

5 8 9 10 12 13 15 16

El programa creará automáticamente
los intervalos y la tabla.
""")

        # VARIABLES
        variables_texto = st.text_area(
            "📌 Variables",
            placeholder="5 8 9 10 12 13 15 16",
            height=180,
            key="variables_copiadas"
        )

        st.write("")

        # TOTAL
        total_variables = st.number_input(
            "🔢 Total de variables",
            min_value=1,
            step=1,
            key="total_variables_copiadas"
        )

        st.write("")

        # CANTIDAD DE INTERVALOS
        cantidad_intervalos = st.number_input(
            "📊 Cantidad de intervalos",
            min_value=1,
            step=1,
            value=5,
            key="cantidad_intervalos"
        )

        st.write("")

        # AMPLITUD
        amplitud = st.number_input(
            "📏 Amplitud",
            min_value=1,
            step=1,
            value=5,
            key="amplitud_intervalos"
        )

        st.write("")

        # BOTONES

        if st.button(
            "📊 Generar intervalos",
            key="generar_intervalos"
        ):

            try:

                # ==========================
                # LIMPIAR VARIABLES
                # ==========================

                texto = variables_texto.replace(",", " ")

                numeros = texto.split()

                variables = []

                for numero in numeros:
                    variables.append(float(numero))

                # ==========================
                # VALIDAR TOTAL
                # ==========================

                if len(variables) != total_variables:

                    st.error(
                        f"❌ El total indicado es {total_variables} "
                        f"pero se encontraron {len(variables)} datos."
                    )

                else:

                    # ==========================
                    # MÍNIMO Y MÁXIMO
                    # ==========================

                    minimo = min(variables)

                    maximo = max(variables)

                    # ==========================
                    # RANGO
                    # ==========================

                    rango = maximo - minimo

                    # ==========================
                    # CAPACIDAD
                    # ==========================

                    capacidad = (
                        cantidad_intervalos
                        * amplitud
                    )

                    # ==========================
                    # SOBRANTE
                    # ==========================

                    sobrante = (
                        capacidad
                        - rango
                    )

                    # ==========================
                    # VALIDACIÓN
                    # ==========================

                    if sobrante < 0:

                        st.error(
                            "❌ La amplitud y los intervalos "
                            "no alcanzan para cubrir "
                            "todos los datos."
                        )

                    else:

                        # ==========================
                        # REPARTIR SOBRANTE
                        # ==========================

                        mitad = sobrante / 2

                        inicio = minimo - mitad

                        final = maximo + mitad

                        # ==========================
                        # GENERAR INTERVALOS
                        # ==========================

                        intervalos = []

                        actual = inicio

                        for _ in range(cantidad_intervalos):

                            siguiente = actual + amplitud

                            intervalos.append(
                                (actual, siguiente)
                            )

                            actual = siguiente

                        # GUARDAR DATOS
                        st.session_state.intervalos = intervalos
                        st.session_state.variables = variables
                        st.session_state.total_variables = total_variables
    

                        # ==========================
                        # EXPLICACIÓN
                        # ==========================

                        st.subheader(
                            "📋 Explicación del procedimiento"
                        )

                        st.write(
                            f"🔹 Mínimo encontrado: {int(minimo)}"
                        )

                        st.write(
                            f"🔹 Máximo encontrado: {int(maximo)}"
                        )

                        st.write(
                            f"🔹 Rango: {int(maximo)} - {int(minimo)} = {int(rango)}"
                        )

                        st.write(
                            f"🔹 Capacidad: "
                            f"{cantidad_intervalos} × "
                            f"{amplitud} = {int(capacidad)}"
                        )

                        st.write(
                            f"🔹 Sobrante: "
                            f"{int(capacidad)} - {int(rango)} = {int(sobrante)}"
                        )

                        st.write(
                            f"🔹 Distribución: "
                            f"{int(sobrante)}/2 = {int(mitad)}"
                        )

                        st.write(
                            f"🔹 Inicio: "
                            f"{int(minimo)} - {int(mitad)} = {int(inicio)}"
                        )

                        st.write(
                            f"🔹 Final: "
                            f"{int(maximo)} + {int(mitad)} = {int(final)}"
                        )

                        st.subheader(
                                "📊 Intervalos generados"
                        )

                        for i, intervalo in enumerate(intervalos):

                            inferior = intervalo[0]
                            superior = intervalo[1]

                            if i == len(intervalos) - 1:

                                st.write(
                                    f"[{int(inferior)} - {int(superior)}]"
                                )

                            else:

                                st.write(
                                    f"[{int(inferior)} - {int(superior)})"
                            )

    
        
            except Exception as e:

                st.exception(e)
                
            # =====================================
# TABLA DE FRECUENCIA
# =====================================

if "intervalos" in st.session_state:

    st.write("")

    if st.button(
        "📋 Generar tabla de frecuencia",
        key="tabla_frecuencia"
    ):

        intervalos = st.session_state.intervalos
        variables = st.session_state.variables
        total_variables = st.session_state.total_variables

        # ==========================
        # fi
        # ==========================

        fi = []

        for i, intervalo in enumerate(intervalos):

            inferior = intervalo[0]
            superior = intervalo[1]

            contador = 0

            for valor in variables:

                if i == len(intervalos) - 1:

                    if (
                        valor >= inferior
                        and valor <= superior
                    ):
                        contador += 1

                else:

                    if (
                        valor >= inferior
                        and valor < superior
                    ):
                        contador += 1

            fi.append(contador)

        # ==========================
        # Fi
        # ==========================

        Fi = []

        acumulado = 0

        for valor in fi:

            acumulado += valor

            Fi.append(acumulado)

        # ==========================
        # hi
        # ==========================

        hi = []

        for valor in fi:

            hi.append(
                round(
                    valor / total_variables,
                    4
                )
            )

        # ==========================
        # Hi
        # ==========================

        Hi = []

        acumulado_hi = 0

        for valor in hi:

            acumulado_hi += valor

            Hi.append(
                round(
                    acumulado_hi,
                    4
                )
            )

        # ==========================
        # %
        # ==========================

        porcentajes = []

        for valor in hi:

            porcentajes.append(
                round(
                    valor * 100,
                    2
                )
            )

        # ==========================
        # Sectores
        # ==========================

        sectores = []

        for valor in hi:

            sectores.append(
                round(
                    valor * 360,
                    2
                )
            )

        # ==========================
        # xi
        # ==========================

        xi = []

        for intervalo in intervalos:

            marca = (
                intervalo[0]
                + intervalo[1]
            ) / 2

            xi.append(marca)

        # ==========================
        # TEXTO INTERVALOS
        # ==========================

        texto_intervalos = []

        for i, intervalo in enumerate(intervalos):

            inferior = int(intervalo[0])
            superior = int(intervalo[1])

            if i == len(intervalos) - 1:

                texto_intervalos.append(
                    f"[{inferior} - {superior}]"
                )

            else:

                texto_intervalos.append(
                    f"[{inferior} - {superior})"
                )

        # ==========================
        # TABLA
        # ==========================

        tabla = pd.DataFrame({

            "Intervalo":
            texto_intervalos,

            "xi":
            xi,

            "fi":
            fi,

            "Fi":
            Fi,

            "hi":
            hi,

            "Hi":
            Hi,

            "%":
            porcentajes,

            "Sectores":
            sectores

        })

        st.subheader(
            "📊 Tabla de frecuencia"
        )

        st.dataframe(
            tabla,
            use_container_width=True
        )

        # ==========================
        # VALIDACIONES
        # ==========================

        st.subheader(
            "📋 Verificaciones"
        )

        # fi

        if sum(fi) == total_variables:

            st.success(
                f"✅ Σ fi = {sum(fi)} | Total = {total_variables}"
            )

        else:

            st.error(
                f"❌ Σ fi = {sum(fi)} | Total = {total_variables}"
            )

        # Fi

        if Fi[-1] == total_variables:

            st.success(
                f"✅ Último Fi = {Fi[-1]}"
            )

        else:

            st.error(
                f"❌ Último Fi = {Fi[-1]}"
            )

        # hi

        if round(sum(hi), 3) == 1:

            st.success(
                f"✅ Σ hi = {round(sum(hi),3)}"
            )

        else:

            st.error(
                f"❌ Σ hi = {round(sum(hi),3)}"
            )

        # Hi

        if round(Hi[-1], 3) == 1:

            st.success(
                f"✅ Último Hi = {round(Hi[-1],3)}"
            )

        else:

            st.error(
                f"❌ Último Hi = {round(Hi[-1],3)}"
            )

        # %

        if round(sum(porcentajes), 0) == 100:

            st.success(
                f"✅ Σ % = {round(sum(porcentajes),2)}"
            )

        else:

            st.error(
                f"❌ Σ % = {round(sum(porcentajes),2)}"
            )

        # Sectores

        if round(sum(sectores), 0) == 360:

            st.success(
                f"✅ Σ Sectores = {round(sum(sectores),2)}"
            )

        else:

            st.error(
                f"❌ Σ Sectores = {round(sum(sectores),2)}"
            )


# =====================================
# RESULTADOS
# =====================================

elif st.session_state.pagina == "resultado":

    if st.button("⬅ Volver a Datos simples"):

        st.session_state.pagina = "simples"
        st.rerun()

    st.title("📋 RESULTADOS")

    datos = st.session_state.resultado

    tabla = datos["tabla"]

    total_usuario = datos["total_usuario"]

    st.dataframe(
        tabla,
        use_container_width=True
    )

    total_fi = int(tabla["fi"].sum())

    ultimo_Fi = int(tabla["Fi"].iloc[-1])

    suma_hi = round(tabla["hi"].sum(), 3)

    ultimo_Hi = round(tabla["Hi"].iloc[-1], 3)

    suma_porcentaje = round(tabla["%"].sum(), 3)

    suma_sectores = round(tabla["Sectores"].sum(), 3)

    st.subheader("📋 RESUMEN TOTAL")

    st.write("Σ fi =", total_fi)
    st.write("Último Fi =", ultimo_Fi)

    st.write("Σ hi =", suma_hi)
    st.write("Último Hi =", ultimo_Hi)

    st.write("Σ % =", suma_porcentaje)
    st.write("Σ Sectores =", suma_sectores)

    st.subheader("✅ Validaciones")

    if total_usuario == total_fi:

        st.success("Total correcto")

    else:

        st.error("Total incorrecto")

    if total_usuario == ultimo_Fi:

        st.success("Fi correcto")

    else:

        st.error("Fi incorrecto")

    if abs(suma_hi - 1) <= 0.001:

        st.success("hi correcta")

    else:

        st.error("hi incorrecta")

    if abs(ultimo_Hi - 1) <= 0.001:

        st.success("Hi correcta")

    else:

        st.error("Hi incorrecta")

    if round(suma_porcentaje) == 100:

        st.success("% correcto")

    else:

        st.error("% incorrecto")

    if round(suma_sectores) == 360:

        st.success("Sectores correctos")

    else:

        st.error("Sectores incorrectos")