# Référence : Système

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`System`](#system) · [`SystemComponent`](#systemcomponent) · [`MainSystem`](#mainsystem) · [`MainSystemComponent`](#mainsystemcomponent) · [`OperatingSystem`](#operatingsystem) · [`OperatingSystemTool`](#operatingsystemtool) · [`Processor`](#processor) · [`ProcessorTool`](#processortool) · [`RamTool`](#ramtool) · [`SystemStockageTool`](#systemstockagetool) · [`SystemTool`](#systemtool) · [`SystemStockage`](#systemstockage) · [`MainOperatingSystem`](#mainoperatingsystem) · [`MainProcessor`](#mainprocessor) · [`Ram`](#ram) · [`MainSystemStockage`](#mainsystemstockage) · [`MainRam`](#mainram)

## System

Fichier : [`classes/systems/system.py`](../../../classes/systems/system.py) · Hérite de : `MainClass`

```text
class contained all informations of a system (computer, server, ...):
```

**Paramètres de création ajoutés par cette classe**

- `systemName: str = ''`
- `systemMachine: str = ''`
- `systemMacAddress: str = ''`
- `systemIp: str = ''`
- `systemBootDatetime: datetime.datetime = None`
- `systemDatetime: datetime.datetime = None`
- `systemComponents: dict = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `systemName` | oui | name of the system on the network (str) |
| `systemMachine` | oui | type of machine of the system ("AMD64", "x86\_64", "arm64") (str) |
| `systemMacAddress` | oui | mac address of the system (str) |
| `systemIp` | oui | ip address of the system on its local network (str) |
| `systemBootDatetime` | oui | datetime of the last start of the system, in UTC (datetime or None) |
| `systemBootDatetimeIsoFormat` | non | (str) |
| `systemDatetime` | oui | datetime of the system when its informations were read, in UTC (datetime or None) |
| `systemDatetimeIsoFormat` | non | (str) |
| `systemComponents` | oui | components of the system, each key contains a component or a list of components (dict) |

**Méthodes ajoutées par cette classe**

#### `get_component_class` *(statique)*

```python
get_component_class(componentType: str)
```

```text
get the class of a type of component, SystemComponent is used for an unknown type
```

Renvoie : class

#### `copy_components` *(statique)*

```python
copy_components(systemComponents: dict)
```

```text
copy a dict of components and its lists, the components are the same instances
```

Renvoie : dict

#### `component_to_dict` *(statique)*

```python
component_to_dict(component, excludeChecksum: bool = False)
```

```text
trans type a component or a list of components
```

Renvoie : dict or list

#### `convert_system_datetime` *(statique)*

```python
convert_system_datetime(value: datetime, attributeName: str)
```

```text
convert a datetime of the system in UTC, a datetime without timezone is in the local time of the computer
```

Renvoie : datetime (None if the datetime is unknown)

#### `component_from_dict` *(statique)*

```python
component_from_dict(data)
```

```text
build again a component or a list of components, without search on the computer for the saved values
```

Renvoie : SystemComponent or list

#### `have_component`

```python
have_component(componentKey: str)
```

```text
check if the system have a component
```

Renvoie : bool

#### `add_component`

```python
add_component(componentKey: str, component)
```

```text
add a component or a list of components, an existing key is refused
```

Renvoie : bool

#### `remove_component`

```python
remove_component(componentKey: str)
```

```text
remove a component
```

Renvoie : bool

#### `restore_system_informations`

```python
restore_system_informations(data: dict)
```

```text
set the informations of the system from a dict, the components are built again
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## SystemComponent

Fichier : [`classes/systems/systemComponents/systemComponent.py`](../../../classes/systems/systemComponents/systemComponent.py) · Hérite de : `MainClass`

```text
class contained all basic informations of a component of a system:
```

**Paramètres de création ajoutés par cette classe**

- `componentName: str = ''`
- `componentType: str = 'systemComponent'`
- `systemId: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `componentName` | oui | name of the component (str) |
| `componentType` | non | type of the component, fixed at the creation (str) |
| `systemId` | oui | id of the system associated to the component (int) |

**Méthodes ajoutées par cette classe**

#### `restore_component_informations`

```python
restore_component_informations(data: dict)
```

```text
set the informations of the component from a dict
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## MainSystem

Fichier : [`classes/systems/mainSystem.py`](../../../classes/systems/mainSystem.py) · Hérite de : `System`

```text
class contained all informations of the computer which executes the program, searched with the SystemTool:
```

**Méthodes ajoutées par cette classe**

#### `search_system_informations`

```python
search_system_informations()
```

```text
search the informations of the computer with the SystemTool, the components added by the user are kept
```

Renvoie : bool

#### `search_system_components`

```python
search_system_components()
```

```text
search the components of the computer
```

Renvoie : dict (processor, operatingSystem, ram, stockages (list))

#### `refresh`

```python
refresh()
```

```text
search again the informations and the components of the computer
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`

## MainSystemComponent

Fichier : [`classes/systems/systemComponents/mainSystemComponent.py`](../../../classes/systems/systemComponents/mainSystemComponent.py) · Hérite de : `SystemComponent`

```text
class contained all basic informations of a component of the computer which executes the program:
```

**Méthodes ajoutées par cette classe**

#### `search_component_informations`

```python
search_component_informations()
```

```text
search the informations of the component on the computer
(each component has its own method: here nothing is searched)
```

Renvoie : dict

#### `refresh`

```python
refresh()
```

```text
search again the informations of the component on the computer
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `restore_informations`, `update`

## OperatingSystem

Fichier : [`classes/systems/systemComponents/operatingSystems/operatingSystem.py`](../../../classes/systems/systemComponents/operatingSystems/operatingSystem.py) · Hérite de : `SystemComponent`

```text
class contained all informations of an operating system:
```

**Paramètres de création ajoutés par cette classe**

- `operatingSystemRelease: str = ''`
- `operatingSystemVersion: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `operatingSystemRelease` | oui | release of the operating system (str) |
| `operatingSystemVersion` | oui | complete version of the operating system (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_component_informations`, `update`, `to_dict`

## OperatingSystemTool

Fichier : [`classes/tools/systemTools/systemComponentTools/operatingSystemTools/operatingSystemTool.py`](../../../classes/tools/systemTools/systemComponentTools/operatingSystemTools/operatingSystemTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of an operating system tool:
```

**Méthodes ajoutées par cette classe**

#### `get_operating_system_name` *(statique)*

```python
get_operating_system_name()
```

```text
get the name of the operating system: "Windows", "Linux", "Darwin" (macOS)
```

Renvoie : str ("" if the name is unknown)

#### `get_operating_system_release` *(statique)*

```python
get_operating_system_release()
```

```text
get the release of the operating system: "11"
```

Renvoie : str ("" if the release is unknown)

#### `get_operating_system_version` *(statique)*

```python
get_operating_system_version()
```

```text
get the complete version of the operating system: "10.0.26100"
```

Renvoie : str ("" if the version is unknown)

#### `get_operating_system_full_name` *(statique)*

```python
get_operating_system_full_name()
```

```text
get a name made to be read by a user: "Windows 11", "Ubuntu 24.04.1 LTS", "macOS 15.1"
```

Renvoie : str ("" if the name is unknown)

#### `is_windows` *(statique)*

```python
is_windows()
```

```text
know if the computer uses Windows
```

Renvoie : bool

#### `is_linux` *(statique)*

```python
is_linux()
```

```text
know if the computer uses Linux
```

Renvoie : bool

#### `is_macos` *(statique)*

```python
is_macos()
```

```text
know if the computer uses macOS
```

Renvoie : bool

#### `is_raspberry_pi_os` *(statique)*

```python
is_raspberry_pi_os()
```

```text
know if the computer uses Raspberry Pi OS (named Raspbian before), the system made for the Raspberry Pi
```

Renvoie : bool (False for the other systems of the Raspberry Pi: Ubuntu, DietPi...)

#### `read_system_file` *(statique)*

```python
read_system_file(filePath: str)
```

```text
read a small information file given by Linux (nothing is changed on the disk)
```

Renvoie : str ("" if the file does not exist or if the system refuses the access)

#### `get_operating_system_informations` *(statique)*

```python
get_operating_system_informations()
```

```text
get all the informations of the operating system in one time
```

Renvoie : dict (name, release, version)

## Processor

Fichier : [`classes/systems/systemComponents/processors/processor.py`](../../../classes/systems/systemComponents/processors/processor.py) · Hérite de : `SystemComponent`

```text
class contained all informations of a processor:
```

**Paramètres de création ajoutés par cette classe**

- `processorMaxFrequency: float = -1.0`
- `processorMinFrequency: float = -1.0`
- `processorCurrentFrequency: float = -1.0`
- `processorUsagePercentage: float = -1.0`
- `processorCoreCount: int = -1`
- `processorThreadCount: int = -1`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `processorMaxFrequency` | oui | maximum frequency of the processor in MHz, -1.0 if it is unknown (float) |
| `processorMinFrequency` | oui | minimum frequency of the processor in MHz, -1.0 if it is unknown (float) |
| `processorCurrentFrequency` | oui | current frequency of the processor in MHz, -1.0 if it is unknown (float) |
| `processorUsagePercentage` | oui | usage percentage of the processor, -1.0 if it is unknown (float) |
| `processorCoreCount` | oui | number of physical cores of the processor, -1 if it is unknown (int) |
| `processorThreadCount` | oui | number of threads of the processor, -1 if it is unknown (int) |

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_component_informations`, `update`, `to_dict`

## ProcessorTool

Fichier : [`classes/tools/systemTools/systemComponentTools/processorTools/processorTool.py`](../../../classes/tools/systemTools/systemComponentTools/processorTools/processorTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a processor tool:
```

**Méthodes ajoutées par cette classe**

#### `get_processor_name` *(statique)*

```python
get_processor_name()
```

```text
get the commercial name of the processor: "Intel(R) Core(TM) i7-9700K CPU @ 3.60GHz"
```

Renvoie : str (technical name if the commercial name is unknown, "" if nothing is known)

#### `read_windows_processor_name` *(statique)*

```python
read_windows_processor_name()
```

```text
read the commercial name of the processor in the registry of Windows (nothing is changed in it)
```

Renvoie : str ("" if the name is not found)

#### `read_linux_processor_name` *(statique)*

```python
read_linux_processor_name()
```

```text
read the commercial name of the processor in the file /proc/cpuinfo of Linux
```

Renvoie : str ("" if the name is not found)

#### `read_raspberry_processor_name` *(statique)*

```python
read_raspberry_processor_name()
```

```text
read the name of the processor of a Raspberry Pi: "BCM2712" (its 64 bits systems do not write it in /proc/cpuinfo)
```

Renvoie : str ("" if the computer is not a Raspberry Pi)

#### `read_macos_processor_name` *(statique)*

```python
read_macos_processor_name()
```

```text
read the commercial name of the processor with the sysctl command of macOS (nothing is changed on the computer)
```

Renvoie : str ("" if the name is not found)

#### `get_processor_core_count` *(statique)*

```python
get_processor_core_count()
```

```text
get the number of physical cores of the processor
```

Renvoie : int (-1 if the number is unknown)

#### `get_processor_thread_count` *(statique)*

```python
get_processor_thread_count()
```

```text
get the number of threads of the processor (tasks which it can do at the same time)
```

Renvoie : int (-1 if the number is unknown)

#### `get_processor_max_frequency` *(statique)*

```python
get_processor_max_frequency()
```

```text
get the maximum frequency of the processor, in MHz
```

Renvoie : float (-1.0 if the frequency is unknown)

#### `get_processor_min_frequency` *(statique)*

```python
get_processor_min_frequency()
```

```text
get the minimum frequency of the processor, in MHz
```

Renvoie : float (-1.0 if the frequency is unknown)

#### `get_processor_current_frequency` *(statique)*

```python
get_processor_current_frequency()
```

```text
get the current frequency of the processor, in MHz
```

Renvoie : float (-1.0 if the frequency is unknown)

#### `get_processor_usage_percentage` *(statique)*

```python
get_processor_usage_percentage(measureDuration: float = 1)
```

```text
measure the usage of the processor, the program waits during the measure (in seconds)
```

Renvoie : float between 0 and 100 (-1.0 if the usage is unknown or if the duration is not usable)

#### `get_processor_usage_by_thread` *(statique)*

```python
get_processor_usage_by_thread(measureDuration: float = 1)
```

```text
measure the usage of each thread of the processor, the program waits during the measure (in seconds)
```

Renvoie : list of float (\[\] if the usage is unknown or if the duration is not usable)

#### `get_processor_temperature` *(statique)*

```python
get_processor_temperature()
```

```text
get the temperature of the processor in degrees Celsius (given only by Linux)
```

Renvoie : float (-1.0 if the temperature is unknown)

#### `get_processor_informations` *(statique)*

```python
get_processor_informations()
```

```text
get all the informations of the processor in one time
```

Renvoie : dict (name, maxFrequency, minFrequency, currentFrequency, usagePercentage, coreCount, threadCount)

## RamTool

Fichier : [`classes/tools/systemTools/systemComponentTools/systemStockageTools/ramTool.py`](../../../classes/tools/systemTools/systemComponentTools/systemStockageTools/ramTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a ram tool:
```

**Méthodes ajoutées par cette classe**

#### `get_ram_memory` *(statique)*

```python
get_ram_memory()
```

```text
get the memory of the ram, in bytes
```

Renvoie : dict (total, used, available, usagePercentage), the values are -1 if the memory is unknown

#### `get_ram_total_memory` *(statique)*

```python
get_ram_total_memory()
```

```text
get the total memory of the ram, in bytes
```

Renvoie : int (-1 if the memory is unknown)

#### `get_ram_used_memory` *(statique)*

```python
get_ram_used_memory()
```

```text
get the used memory of the ram, in bytes
```

Renvoie : int (-1 if the memory is unknown)

#### `get_ram_available_memory` *(statique)*

```python
get_ram_available_memory()
```

```text
get the memory of the ram which can be given to the programs, in bytes
```

Renvoie : int (-1 if the memory is unknown)

#### `get_ram_usage_percentage` *(statique)*

```python
get_ram_usage_percentage()
```

```text
get the percentage of the ram used
```

Renvoie : float (-1.0 if the memory is unknown)

#### `get_swap_memory` *(statique)*

```python
get_swap_memory()
```

```text
get the memory of the disk used by the system when the ram is full, in bytes
```

Renvoie : dict (total, used, available, usagePercentage), the values are -1 if the memory is unknown

#### `get_ram_informations` *(statique)*

```python
get_ram_informations()
```

```text
get all the informations of the ram in one time
```

Renvoie : dict (totalMemory, usedMemory, availableMemory, usagePercentage)

## SystemStockageTool

Fichier : [`classes/tools/systemTools/systemComponentTools/systemStockageTools/systemStockageTool.py`](../../../classes/tools/systemTools/systemComponentTools/systemStockageTools/systemStockageTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a system stockage tool:
```

**Méthodes ajoutées par cette classe**

#### `read_partitions` *(statique)*

```python
read_partitions()
```

```text
read the stockages known by the system
```

Renvoie : list of the partitions given by psutil (\[\] in case of failure)

#### `get_stockage_paths` *(statique)*

```python
get_stockage_paths()
```

```text
get the paths of all the stockages of the computer: "C:\" on Windows, "/" on Linux and macOS
```

Renvoie : list of str

#### `get_stockage_name` *(statique)*

```python
get_stockage_name(stockagePath: str)
```

```text
get the name given by the system to a stockage
```

Renvoie : str ("" if the stockage is unknown)

#### `get_stockage_format` *(statique)*

```python
get_stockage_format(stockagePath: str)
```

```text
get the format of a stockage: "NTFS", "ext4", "apfs"
```

Renvoie : str ("" if the stockage is unknown)

#### `is_stockage_read_only` *(statique)*

```python
is_stockage_read_only(stockagePath: str)
```

```text
know if nothing can be written on a stockage: cd, system image
(such a stockage is often full at 100 %, it is normal)
```

Renvoie : bool (False if the stockage is unknown)

#### `get_stockage_memory` *(statique)*

```python
get_stockage_memory(stockagePath: str)
```

```text
get the memory of a stockage, in bytes
```

Renvoie : dict (total, used, available, usagePercentage), the values are -1 if the stockage is unknown or not readable (cd reader without cd)

#### `get_stockage_total_memory` *(statique)*

```python
get_stockage_total_memory(stockagePath: str)
```

```text
get the total memory of a stockage, in bytes
```

Renvoie : int (-1 if the stockage is unknown or not readable)

#### `get_stockage_used_memory` *(statique)*

```python
get_stockage_used_memory(stockagePath: str)
```

```text
get the used memory of a stockage, in bytes
```

Renvoie : int (-1 if the stockage is unknown or not readable)

#### `get_stockage_available_memory` *(statique)*

```python
get_stockage_available_memory(stockagePath: str)
```

```text
get the available memory of a stockage, in bytes
```

Renvoie : int (-1 if the stockage is unknown or not readable)

#### `get_stockage_usage_percentage` *(statique)*

```python
get_stockage_usage_percentage(stockagePath: str)
```

```text
get the percentage of the memory used on a stockage
```

Renvoie : float (-1.0 if the stockage is unknown or not readable)

#### `have_enough_memory` *(statique)*

```python
have_enough_memory(stockagePath: str, neededMemory: int)
```

```text
know if a stockage can receive a number of bytes (example: before a copy)
```

Renvoie : bool (False if the stockage is unknown or if a value is not usable)

#### `format_memory` *(statique)*

```python
format_memory(memory: int)
```

```text
get a number of bytes in a text made to be read by a user: "15.9 GB"
```

Renvoie : str ("" if the value is unknown or not usable)

#### `get_stockage_informations` *(statique)*

```python
get_stockage_informations(stockagePath: str)
```

```text
get all the informations of a stockage in one time
```

Renvoie : dict (path, name, format, totalMemory, usedMemory, availableMemory, usagePercentage)

#### `get_stockages_informations` *(statique)*

```python
get_stockages_informations()
```

```text
get all the informations of all the stockages of the computer
```

Renvoie : list of dict

## SystemTool

Fichier : [`classes/tools/systemTools/systemTool.py`](../../../classes/tools/systemTools/systemTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a system tool:
```

**Méthodes ajoutées par cette classe**

#### `get_system_name` *(statique)*

```python
get_system_name()
```

```text
get the name of the computer on the network
```

Renvoie : str ("" if the name is unknown)

#### `get_system_machine` *(statique)*

```python
get_system_machine()
```

```text
get the type of machine of the computer: "AMD64", "x86_64", "arm64"
```

Renvoie : str ("" if the machine is unknown)

#### `get_system_model` *(statique)*

```python
get_system_model()
```

```text
get the model of a card computer: "Raspberry Pi 5 Model B Rev 1.0"
```

Renvoie : str ("" for the other computers)

#### `is_raspberry_pi` *(statique)*

```python
is_raspberry_pi()
```

```text
know if the computer is a Raspberry Pi, with any system (Raspberry Pi OS, Ubuntu, DietPi...)
```

Renvoie : bool

#### `is_keyboard_available` *(statique)*

```python
is_keyboard_available()
```

```text
know if the user can write with a real keyboard: one is plugged (Linux), or the computer is not used as a tablet (Windows)
(only the devices which have all the letters are counted: a power button or a remote control is also a keyboard for Linux)
```

Renvoie : bool (True if it is unknown: almost all the computers have a keyboard)

#### `has_letters` *(statique)*

```python
has_letters(keysText: str)
```

```text
read the keys of a device of Linux: groups of hexadecimal digits, the last one is the first group, and each bit is a key
```

Renvoie : bool (True if all the letters are there)

#### `get_system_ip` *(statique)*

```python
get_system_ip()
```

```text
get the ip address used by the computer on its local network (nothing is sent on the network)
```

Renvoie : str ("" if the address is unknown)

#### `get_system_network_interfaces` *(statique)*

```python
get_system_network_interfaces()
```

```text
get the addresses of all the network interfaces of the computer
```

Renvoie : list of dict (name, ip, macAddress, isActive), \[\] if they are unknown

#### `normalize_mac_address` *(statique)*

```python
normalize_mac_address(macAddress: str)
```

```text
write a mac address always in the same way on all the systems: "a1:b2:c3:d4:e5:f6" (Windows writes "A1-B2-C3-D4-E5-F6")
```

Renvoie : str ("" if the value is not a mac address)

#### `get_system_mac_address` *(statique)*

```python
get_system_mac_address()
```

```text
get the mac address of the network card used by the computer
```

Renvoie : str ("" if the address is unknown)

#### `get_system_datetime` *(statique)*

```python
get_system_datetime()
```

```text
get the current datetime of the computer, in UTC
```

Renvoie : datetime

#### `get_system_boot_datetime` *(statique)*

```python
get_system_boot_datetime()
```

```text
get the datetime of the last start of the computer, in UTC
```

Renvoie : datetime (None if the start is unknown)

#### `get_system_uptime` *(statique)*

```python
get_system_uptime()
```

```text
get the number of seconds since the last start of the computer
```

Renvoie : int (-1 if the start is unknown)

#### `get_system_process_count` *(statique)*

```python
get_system_process_count()
```

```text
get the number of programs in progress on the computer
```

Renvoie : int (-1 if the number is unknown)

#### `get_system_battery` *(statique)*

```python
get_system_battery()
```

```text
get the state of the battery of the computer
```

Renvoie : dict (percentage, isPlugged), {} if the computer has no battery

#### `get_system_informations` *(statique)*

```python
get_system_informations()
```

```text
get all the informations of the computer in one time
```

Renvoie : dict (name, machine, macAddress, ip, bootDatetime, datetime)

## SystemStockage

Fichier : [`classes/systems/systemComponents/systemStockages/systemStockage.py`](../../../classes/systems/systemComponents/systemStockages/systemStockage.py) · Hérite de : `SystemComponent`, `Folder`

```text
class contained all informations of a stockage of a system (a stockage is also a folder: the root of the disk):
```

**Paramètres de création ajoutés par cette classe**

- `stockageTotalMemory: int = -1`
- `stockageUsedMemory: int = -1`
- `stockageAvailableMemory: int = -1`
- `stockageUsagePercentage: float = -1.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `stockageTotalMemory` | oui | total memory in bytes, -1 if it is unknown (int) |
| `stockageUsedMemory` | oui | used memory in bytes, -1 if it is unknown (int) |
| `stockageAvailableMemory` | oui | available memory in bytes, -1 if it is unknown (int) |
| `stockageUsagePercentage` | oui | percentage of the memory used, -1.0 if it is unknown (float) |
| `strStockageTotalMemory` | non | same value made to be read by a user: "15.9 GB", "" if it is unknown (str) |
| `strStockageUsedMemory` | non | same value made to be read by a user: "15.9 GB", "" if it is unknown (str) |
| `strStockageAvailableMemory` | non | same value made to be read by a user: "15.9 GB", "" if it is unknown (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_component_informations`, `update`, `to_dict`, `from_dict`

## MainOperatingSystem

Fichier : [`classes/systems/systemComponents/operatingSystems/mainOperatingSystem.py`](../../../classes/systems/systemComponents/operatingSystems/mainOperatingSystem.py) · Hérite de : `MainSystemComponent`, `OperatingSystem`

```text
class contained all informations of the operating system of the computer which executes the program, searched with the OperatingSystemTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_component_informations`

## MainProcessor

Fichier : [`classes/systems/systemComponents/processors/mainProcessor.py`](../../../classes/systems/systemComponents/processors/mainProcessor.py) · Hérite de : `MainSystemComponent`, `Processor`

```text
class contained all informations of the processor of the computer which executes the program, searched with the ProcessorTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_component_informations`

## Ram

Fichier : [`classes/systems/systemComponents/systemStockages/ram.py`](../../../classes/systems/systemComponents/systemStockages/ram.py) · Hérite de : `SystemStockage`

```text
class contained all informations of the ram of a system (a stockage without folder: folderPath is always empty):
```

**Méthodes de ses mères réécrites par cette classe** : `restore_folder_informations`

## MainSystemStockage

Fichier : [`classes/systems/systemComponents/systemStockages/mainSystemStockage.py`](../../../classes/systems/systemComponents/systemStockages/mainSystemStockage.py) · Hérite de : `MainSystemComponent`, `SystemStockage`

```text
class contained all informations of a stockage of the computer which executes the program, searched with the FolderTool and the SystemStockageTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_component_informations`, `restore_informations`, `refresh`, `update`

## MainRam

Fichier : [`classes/systems/systemComponents/systemStockages/mainRam.py`](../../../classes/systems/systemComponents/systemStockages/mainRam.py) · Hérite de : `MainSystemStockage`, `Ram`

```text
class contained all informations of the ram of the computer which executes the program, searched with the RamTool:
```

**Méthodes de ses mères réécrites par cette classe** : `search_component_informations`, `refresh`, `update`
