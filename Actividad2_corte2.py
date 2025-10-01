import tkinter as Ventana

class Vehiculo:

    def __init__(self, Placa, Marca, Color, Tipo, Hora):
        self.Placa=Placa
        self.Marca=Marca
        self.Color=Color
        self.Tipo=Tipo
        self.Hora=Hora

    def get_Placa(self):
        return self.Placa
    def set_Placa(self, Placa):
        self.Placa=Placa
        
    def get_Marca(self):
        return self.Marca
    def set_Marca(self, Marca):
        self.Marca=Marca
        
    def get_Placa(self):
       return self.Placa
    def set_Placa(self, Placa):
        self.Placa=Placa
        
    def get_Color(self):
        return self.Color
    def set_Color(self, Color):
        self.Color=Color
        
    def get_Tipo(self):
        return self.Tipo
    def set_Tipo(self, Tipo):
        self.Tipo=Tipo
        
    def get_Hora(self):
        return self.Hora
    def set_Hora(self, Hora):
        self.Hora=Hora

    def imprimir_info(self):
        msg="Placa: "+self.Placa+" Marca: "+self.Marca+ " Color: "+self.Color+ " Tipo: "+self.Tipo+" Hora: "+self.Hora
        return msg
        
class Formulario:

    def __init__(self):
        self.ColorRojo="red"
        self.ColorAmarillo="yellow"
        self.entryPlaca=" "
        self.entryMarca=" "
        self.entryColor=" "
        self.entryTipo=" "
        self.entryHora=" "
        self.labelResultado=" "
        self.formulario=" "
        self.lista_vehiculos= []


    def get_vehiculo(self):
        return self.vehiculo
    def set_vehiculo(self, vehiculo):
        self.obj_vehiculo=vehiculo

    def iniciar_ventana(self):
        self.formulario=Ventana.Tk() 
        self.formulario.title("Registro de cliente.")
        self.formulario.geometry("800x800")
        self.formulario.resizable(False, False)
        self.formulario.configure(bg="grey")
        self.formulario.configure(cursor="hand2")
        return self.formulario
    
    def iniciar_preguntas(self):

        labelPlaca=Ventana.Label(self.formulario, text="Digite la Placa del auto: ")
        labelPlaca.configure(bg="white", fg="blue", font=("Arial", 14, "bold"))
        labelPlaca.configure(borderwidth=2, relief="raised", width=30, height=1)
        labelPlaca.configure(padx=10, pady=10, anchor="w")
        labelPlaca.pack()

        self.entryPlaca=Ventana.Entry(self.formulario)
        self.entryPlaca.configure(bg="white", fg="black", font=("Arial", 16, "bold"), width=30)
        self.entryPlaca.pack(padx=10, pady=10)

        labelMarca=Ventana.Label(self.formulario, text="Digite la Marca del auto: ")
        labelMarca.configure(bg="white", fg="blue", font=("Arial", 14, "bold"))
        labelMarca.configure(borderwidth=2, relief="raised", width=20, height=1)
        labelMarca.configure(padx=10, pady=10, anchor="w")
        labelMarca.pack()

        self.entryMarca=Ventana.Entry(self.formulario)
        self.entryMarca.configure(bg="white", fg="black", font=("Arial", 16, "bold"), width=30)
        self.entryMarca.pack(padx=10, pady=10)


        labelColor=Ventana.Label(self.formulario, text="Digite el Color del auto: ")
        labelColor.configure(bg="white", fg="blue", font=("Arial", 14, "bold"))
        labelColor.configure(borderwidth=2, relief="raised", width=20, height=1)
        labelColor.configure(padx=10, pady=10, anchor="w")
        labelColor.pack()

        self.entryColor=Ventana.Entry(self.formulario)
        self.entryColor.configure(bg="white", fg="black", font=("Arial", 16, "bold"), width=30)
        self.entryColor.pack(padx=10, pady=10)

        labelTipo=Ventana.Label(self.formulario, text="Digite su Tipo de rol en el conjunto (ejemplo: residente y visitante): ")
        labelTipo.configure(bg="white", fg="blue", font=("Arial", 14, "bold"))
        labelTipo.configure(borderwidth=2, relief="raised", width=30, height=1)
        labelTipo.configure(padx=10, pady=10, anchor="w")
        labelTipo.pack()

        self.entryTipo=Ventana.Entry(self.formulario)
        self.entryTipo.configure(bg="white", fg="black", font=("Arial", 16, "bold"), width=30)
        self.entryTipo.pack(padx=10, pady=10)

        labelHora=Ventana.Label(self.formulario, text="Digite la Hora la que entro en el conjunto: ")
        labelHora.configure(bg="white", fg="blue", font=("Arial", 14, "bold"))
        labelHora.configure(borderwidth=2, relief="raised", width=30, height=1)
        labelHora.configure(padx=10, pady=10, anchor="w")
        labelHora.pack()

        self.entryHora=Ventana.Entry(self.formulario)
        self.entryHora.configure(bg="white", fg="black", font=("Arial", 16, "bold"), width=30)
        self.entryHora.pack(padx=10, pady=10)

        botonEnviar = Ventana.Button(self.formulario, text="Enviar", font=("Arial", 16, "bold"), command=self.tomar_datos)
        botonEnviar.configure(bg="blue", fg="white", width=30)
        botonEnviar.pack(padx=10, pady=30)

    def tomar_datos(self):
        aux_dato="Registros: "
        Placa=self.entryPlaca.get()
        Marca=self.entryMarca.get()
        Color=self.entryColor.get()
        Tipo=self.entryTipo.get()
        Hora=self.entryHora.get()
        self.lista_vehiculos.append(Vehiculo(Placa, Marca, Color, Tipo, Hora))

        self.imprimir_datos(self.lista_vehiculos)
        

    def imprimir_datos(self, datos_lista):

        msg="Registro: "
        for dato in datos_lista:
            msg+="\n"+dato.imprimir_info()

        labelResultado = Ventana.Label(self.formulario, text=msg)
        labelResultado.configure(bg = self.ColorAmarillo)
        labelResultado.pack(padx=10, pady=10)
    


#--------------Codigo principal--------------


obj_carro=Vehiculo( "AXD872", "Toyota", "Rojo", "Residente", "14:00")
obj_carro.imprimir_info()
print(obj_carro)