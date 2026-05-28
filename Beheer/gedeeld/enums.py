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

#======================================= RAPPORTEN ==================================================
class RapportType(Enum):
  NETWERKRAPPORTAGE = "Netwerkrapportage"
  INSPECTIERAPPORT = "Inspectierapport"
  KEURINGSRAPPORT = "Keuringsrapport"
  STORINGSRAPPORT = "Storingsrapport"
  ONDERHOUDSRAPPORT = "Onderhoudsrapport"
  MELDINGSRAPPORT = "Meldingsrapport"