from abc import ABC, abstractmethod
class Locomotora:
    def __init__(self, id_locomotora: str, modelo: str, capacidad_arrastre:float):
        self.id_locomotora = id_locomotora
        self.modelo = modelo
        self.capacidad_arrastre = capacidad_arrastre
        
#decia que queria una clase abstracta no se añadi lo de abc arriba tmb        
class Vagon:
    def __init__(self, id_vagon: str, peso_vacio: float):
        self.id_vagon = id_vagon
        self.peso_vacio = peso_vacio
    @abstractmethod
    def calcular_peso_total(self) -> float:
            pass
        
class VagonCargaSeca(Vagon):
    def __init__(self, id_vagon: str, peso_vacio: float, peso_carga_actual: float):
        super().__init__(id_vagon, peso_vacio)
        self.peso_carga_actual = peso_carga_actual

    def calcular_peso_total(self) -> float:
        return self.peso_vacio + self.peso_carga_actual
    
class VagonCisterna(Vagon):
    def __init__(self, id_vagon: str, peso_vacio: float, capacidad_litros: float, densidad_liquido: float):
        super().__init__(id_vagon, peso_vacio)
        self.capacidad_litros = capacidad_litros
        self.densidad_liquido = densidad_liquido
    def calcular_peso_total(self) -> float:
        return self.peso_vacio + (self.capacidad_litros* self.densidad_liquido)
    
class Tren:
    def __init__(self, id_tren: str, id_locomotora: str, modelo: str, capacidad_arrastre: float):
        self.id_tren = id_tren
        self.locomotora = Locomotora(id_locomotora, modelo, capacidad_arrastre)
        self._vagones = []
        
    def enganchar_vagon(self, vagon: vagon) -> None:
        if self.locomotora.capacidad_arrastre < (self.calcular_peso_total_tren() + vagon.calcular_peso_total()):
            raise ValueError("La locomotora no tiene suficiente capacidad de arrastre para enganchar este vagón.")
        self._vagones.append(vagon)
    
    def obtener_peso_tren(self) -> float:
        peso_total = 0

        for vagon in self.vagones:
            peso_total += vagon.calcular_peso_total()

        return peso_total
        