# Le système : l'ordinateur et ses composants

[Sommaire](../README.md) · [Référence](../reference/classes/systeme.md)

## Décrire l'ordinateur

`MainSystem` décrit l'ordinateur qui exécute ton programme, avec tous ses composants.

```python
from classes.systems.mainSystem import MainSystem

computer = MainSystem(readOnly=False)

print(computer.systemMachine)               # x86_64, AMD64, arm64...
print(computer.systemBootDatetime)          # dernier démarrage, en UTC

processor = computer.systemComponents["processor"]
print(processor.componentName, processor.processorCoreCount, "cœurs")
print(processor.processorUsagePercentage, "%")

ram = computer.systemComponents["ram"]
print(ram.strStockageUsedMemory, "utilisés sur", ram.strStockageTotalMemory)

for stockage in computer.systemComponents["stockages"]:
    print(stockage.folderPath, stockage.stockageUsagePercentage, "%")

print(computer.systemComponents["operatingSystem"].componentName)

computer.refresh()                          # reprend la photo
```

## « Main » ou pas « Main » ?

| Classe | Décrit | Ses valeurs viennent |
| --- | --- | --- |
| `MainSystem`, `MainProcessor`, `MainRam`... | **cet** ordinateur | de l'ordinateur lui-même, avec `refresh()` |
| `System`, `Processor`, `Ram`... | **n'importe quel** ordinateur | de ce que tu lui donnes, par exemple reçu par le réseau |

```mermaid
%%{init: {"class": {"hideEmptyMembersBox": true}}}%%
classDiagram
    direction LR
    MainClass <|-- System
    System <|-- MainSystem
    MainClass <|-- SystemComponent
    SystemComponent <|-- MainSystemComponent
    SystemComponent <|-- Processor
    SystemComponent <|-- OperatingSystem
    SystemComponent <|-- SystemStockage
    Folder <|-- SystemStockage
    SystemStockage <|-- Ram
    MainSystemComponent <|-- MainProcessor
    Processor <|-- MainProcessor
    MainSystemComponent <|-- MainOperatingSystem
    OperatingSystem <|-- MainOperatingSystem
    MainSystemComponent <|-- MainSystemStockage
    SystemStockage <|-- MainSystemStockage
    MainSystemStockage <|-- MainRam
    Ram <|-- MainRam
    System o-- SystemComponent : systemComponents
```

Un disque (`SystemStockage`) est aussi un `Folder` : la racine du disque est un dossier.

## Demander une seule information

Les outils répondent directement, sans créer d'objet.

```python
from classes.tools.systemTools.systemTool import SystemTool
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import ProcessorTool
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import RamTool
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import SystemStockageTool
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import OperatingSystemTool

print(OperatingSystemTool.get_operating_system_full_name())     # Windows 11, Ubuntu 24.04.1 LTS...
print(SystemTool.is_raspberry_pi(), SystemTool.get_system_model())
print(SystemTool.get_system_uptime(), "secondes depuis le démarrage")
print(ProcessorTool.get_processor_temperature(), "°C")          # -1.0 si elle est inconnue
print(RamTool.get_ram_usage_percentage(), "%")

for path in SystemStockageTool.get_stockage_paths():
    print(path, SystemStockageTool.format_memory(SystemStockageTool.get_stockage_available_memory(path)), "libres")
```

| Outil | Méthodes principales |
| --- | --- |
| `SystemTool` | `get_system_name`, `get_system_ip`, `get_system_mac_address`, `get_system_network_interfaces`, `get_system_model`, `is_raspberry_pi`, `get_system_uptime`, `get_system_process_count`, `get_system_battery` |
| `ProcessorTool` | `get_processor_name`, `get_processor_core_count`, `get_processor_usage_percentage`, `get_processor_usage_by_thread`, `get_processor_temperature`, `get_processor_current_frequency` |
| `RamTool` | `get_ram_memory`, `get_ram_usage_percentage`, `get_swap_memory` |
| `SystemStockageTool` | `get_stockage_paths`, `get_stockage_memory`, `have_enough_memory`, `is_stockage_read_only`, `format_memory` |
| `OperatingSystemTool` | `is_windows`, `is_linux`, `is_macos`, `is_raspberry_pi_os`, `get_operating_system_full_name` |

## Les valeurs inconnues

Aucun système ne donne tout. Une information inconnue a toujours une valeur impossible, facile à reconnaître :

| Type | Valeur inconnue |
| --- | --- |
| texte | `""` |
| nombre entier | `-1` |
| nombre à virgule | `-1.0` |
| date | `None` |

La température du processeur, par exemple, n'est donnée que par Linux, donc aussi par le Raspberry Pi.

## Ajouter un composant

```python
from classes.systems.mainSystem import MainSystem
from classes.systems.systemComponents.systemComponent import SystemComponent

computer = MainSystem(readOnly=False)
computer.add_component("sensor", SystemComponent(componentName="capteur de température", componentType="sensor"))

computer.refresh()                              # les composants ajoutés sont gardés
print(computer.have_component("sensor"))        # True
```

## Être prévenu d'un problème

Pour être prévenu quand un disque se remplit ou que le processeur chauffe, utilise le [`SystemMonitor`](surveillance.md#systemmonitor--lordinateur).
