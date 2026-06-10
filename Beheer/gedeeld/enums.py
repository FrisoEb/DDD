from enum import Enum

#======================================= KUNSTWERK ==================================================
class KunstwerkCategorie(Enum):
  BRUG = "Brug"
  TUNNEL = "Tunnel"
  NAT_KUNSTWERK = "Nat kunstwerk"
  BEWEEGBARE_BRUG = "Beweegbare brug"
  GELUIDSSCHERM = "Geluidsscherm"
  VERKEERSKUNDIGE_DRAAGCONSTRUCTIE = "Verkeerskundige draagconstructie"

class ContractStatus(Enum):
  TER_REVIEW = "Ter review"
  GEACCEPTEERD = "Geaccepteerd"
  VAN_KRACHT = "Van kracht"

class SoortOnderdeel(Enum): # Dit zijn overigens voorbeelden, ik ga niet alle onderdelen uitmappen, 
  BRUGDEK = "Brugdek"   # dat kan zelfs gebaseerd op lit. onderzoek bijna niet.  
  LANDHOOFD = "Landhoofd"
  PIJLER = "Pijler"
  BEWEEGBAAR_VAL = "Beweegbaar val"

#======================================= RAPPORTEN ==================================================
class RapportType(Enum):
  NETWERKRAPPORTAGE = "Netwerkrapportage"
  INSPECTIERAPPORT = "Inspectierapport"
  KEURINGSRAPPORT = "Keuringsrapport"
  STORINGSRAPPORT = "Storingsrapport"
  ONDERHOUDSRAPPORT = "Onderhoudsrapport"
  MELDINGSRAPPORT = "Meldingsrapport"

class InformatieRapportType(Enum):
  CONTROLERAPPORT = "Controlerapport"    
  VALIDATIERAPPORT = "Validatierapport"  
  ANALYSERAPPORT = "Analyserapport"  

class InformatieVerwerkingsType(Enum):
  CONTROLE = "Controle"    
  VALIDATIE = "Validatie"  
  ANALYSE = "Analyse"  