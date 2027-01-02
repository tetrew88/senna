# Référence : Domotique : domicile et appareils

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Domicile`](#domicile) · [`ElementManager`](#elementmanager) · [`ElementStorage`](#elementstorage) · [`HomeAutomationDevice`](#homeautomationdevice) · [`HomeAutomationDeviceValue`](#homeautomationdevicevalue) · [`Place`](#place) · [`Protocol`](#protocol) · [`ProtocolDevice`](#protocoldevice) · [`ControllableDevice`](#controllabledevice) · [`DeviceScenarioAction`](#devicescenarioaction) · [`DeviceScenarioCondition`](#devicescenariocondition) · [`DeviceScenarioTrigger`](#devicescenariotrigger) · [`DomicileTool`](#domiciletool) · [`EncryptedElementStorage`](#encryptedelementstorage) · [`Exterior`](#exterior) · [`FolderElementStorage`](#folderelementstorage) · [`HomeAutomationDeviceBooleanValue`](#homeautomationdevicebooleanvalue) · [`HomeAutomationDeviceChoiceValue`](#homeautomationdevicechoicevalue) · [`HomeAutomationDeviceColorValue`](#homeautomationdevicecolorvalue) · [`HomeAutomationDeviceNumberValue`](#homeautomationdevicenumbervalue) · [`HomeAutomationDeviceTextValue`](#homeautomationdevicetextvalue) · [`HomeAutomationDeviceTool`](#homeautomationdevicetool) · [`HomeAutomationManager`](#homeautomationmanager) · [`MultiDevice`](#multidevice) · [`PlaceScenarioCondition`](#placescenariocondition) · [`PlaceScenarioTrigger`](#placescenariotrigger) · [`PlaceTool`](#placetool) · [`Room`](#room) · [`Sensor`](#sensor) · [`ZwaveDevice`](#zwavedevice) · [`BinarySensor`](#binarysensor) · [`ButtonController`](#buttoncontroller) · [`CoverController`](#covercontroller) · [`DeviceScenarioTool`](#devicescenariotool) · [`DomicileManager`](#domicilemanager) · [`HomeAutomationDeviceManager`](#homeautomationdevicemanager) · [`LockController`](#lockcontroller) · [`MeasureSensor`](#measuresensor) · [`OnOffControllableDevice`](#onoffcontrollabledevice) · [`ProtocolManager`](#protocolmanager) · [`ThermostatController`](#thermostatcontroller) · [`ValveController`](#valvecontroller) · [`LightController`](#lightcontroller) · [`MultiSensor`](#multisensor) · [`RemoteController`](#remotecontroller) · [`SirenController`](#sirencontroller) · [`Switch`](#switch) · [`LedStrip`](#ledstrip) · [`LightBulb`](#lightbulb) · [`Plug`](#plug) · [`Relay`](#relay) · [`RgbLightController`](#rgblightcontroller) · [`RgbLedStrip`](#rgbledstrip) · [`RgbLightBulb`](#rgblightbulb)

## Domicile

Fichier : [`classes/homeAutomation/domiciles/domicile.py`](../../../classes/homeAutomation/domiciles/domicile.py) · Hérite de : `MainClass`

```text
class which describes a domicile and contains its rooms and its exteriors

    the domicileId identifies the domicile: it is saved with it and does not change when its name changes
    the domicile does not know its devices: each device keeps the domicileId of its domicile and the placeId of its place

    example:
        domicile = Domicile(domicileName="maison", domicileFloorsCount=1, domicileStatus=DOMICILE_STATUS_OCCUPIED, readOnly=False)
        kitchen = Room(placeName="cuisine", placeType=ROOM_TYPE_KITCHEN, readOnly=False)
        garden = Exterior(placeName="jardin", placeType=EXTERIOR_TYPE_GARDEN, readOnly=False)
        domicile.add_place(kitchen)
        domicile.add_place(garden)

        place = domicile.get_place(kitchen.placeId)

        if place is not None:
            print(place.placeName)

    example of mod, a room with its own class: the domicile finds this class alone when it is loaded, the mod has nothing to register
        class PaintedRoom(Room):
            @property
            def color(self):
                return self.extraData.get("color", "")

        domicile.add_place(PaintedRoom(placeName="chambre", extraData={"color": "blue"}))
```

**Paramètres de création ajoutés par cette classe**

- `domicileName: str = ''`
- `domicilePlaces: list = None`
- `domicileFloorsCount: int = 0`
- `domicileStatus: str = ''`
- `domicileLength: float = None`
- `domicileWidth: float = None`
- `domicileHeight: float = None`
- `domicilePlanFile: str = ''`
- `domicileModelFile: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `domicileId` | non | identifier of the domicile, it is its uuid: the devices keep it (str) |
| `domicileName` | oui | name of the domicile, chosen by the user, "" if it is unknown (str) |
| `domicilePlaces` | oui | rooms and exteriors of the domicile, in the order of their addition, the list is a copy: use add\_place and remove\_place for change it (list(Place)) |
| `domicileRooms` | non | only the rooms (list(Room)) |
| `domicileExteriors` | non | only the exteriors (list(Exterior)) |
| `domicilePlacesCount` | non | number of places (int) |
| `domicileRoomsFloors` | non | floors which have a room, from the lowest to the highest (list(int)) |
| `domicileFloorsCount` | oui | number of floors above the ground floor, it does not depend on the rooms (int (0: only a ground floor)) |
| `domicileStatus` | oui | status of the domicile, one of DOMICILE\_STATUSES or an other text, "" if it is unknown (str) |
| `domicileLength` | oui | length of the domicile in meters (float (None: unknown)) |
| `domicileWidth` | oui | width of the domicile in meters (float (None: unknown)) |
| `domicileHeight` | oui | height of the domicile in meters (float (None: unknown)) |
| `domicileSurface` | non | length x width, in square meters (float (None: a dimension is unknown)) |
| `domicileVolume` | non | length x width x height, in cubic meters (float (None: a dimension is unknown)) |
| `domicilePlanFile` | oui | file of the plan of the domicile, for show it later in 2D, "" if there is none (str) |
| `domicileModelFile` | oui | file of the model of the domicile, for show it later in 3D, "" if there is none (str) |

**Méthodes ajoutées par cette classe**

#### `convert_dimension` *(statique)*

```python
convert_dimension(dimension)
```

```text
convert a conform dimension in float: same rule as the dimensions of a place
```

Renvoie : float (None if the dimension is unknown)

#### `get_place_class` *(statique)*

```python
get_place_class(placeClassName: str)
```

```text
get a class of place from its name: Place, or one of its daughters (Room, Exterior...)
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_place_classes_names` *(statique)*

```python
get_place_classes_names(place: Place)
```

```text
get the name of the class of a place, then the names of its mothers until Place
(they are saved with the place: if the class of a mod is not found, the place is loaded with the first known mother)

    example:
        PaintedRoom -> ["PaintedRoom", "Room", "Place"]
```

Renvoie : list(str)

#### `have_place`

```python
have_place(placeId: str)
```

```text
check if the domicile has a place
```

Renvoie : bool

#### `have_status`

```python
have_status(status: str)
```

```text
check if the domicile has a specific status

    example:
        domicile.have_status(DOMICILE_STATUS_HOLIDAY)
```

Renvoie : bool

#### `get_place`

```python
get_place(placeId: str)
```

```text
get a place from its placeId
(the place is the one of the domicile and can be modified, except if the domicile is locked: it is then a copy)

    example, place of a device:
        domicile.get_place(device.homeAutomationDevicePlaceId)
```

Renvoie : Place (None if the domicile does not have it)

#### `get_places_by_name`

```python
get_places_by_name(placeName: str)
```

```text
get the places which have a name, capital letters or not
```

Renvoie : list(Place) (\[\] if there is none)

#### `get_places_by_type`

```python
get_places_by_type(placeType: str)
```

```text
get the places of a type
```

Renvoie : list(Place) (\[\] if there is none)

#### `get_rooms_by_floor`

```python
get_rooms_by_floor(roomFloor: int)
```

```text
get the rooms of a floor (0: ground floor)
```

Renvoie : list(Room) (\[\] if there is none)

#### `add_place`

```python
add_place(place: Place)
```

```text
add a place at the end of the places
```

Renvoie : bool (False if the class is locked, if the place is not conform or already in the domicile)

#### `remove_place`

```python
remove_place(placeId: str)
```

```text
remove a place from its placeId
(the devices of the place are not changed: the program must give them another place)
```

Renvoie : bool (False if the class is locked or if the domicile does not have the place)

#### `restore_places`

```python
restore_places(placesData: list)
```

```text
build again the places from their data (given by to_dict), an exception is raised if a data is bad
```

Renvoie : bool

#### `restore_place`

```python
restore_place(placeClassesNames: list, placeData: dict)
```

```text
build again one place, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the domicile from being loaded)
```

Renvoie : Place (an exception is raised if a data of the place is bad, or if no class is known)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## ElementManager

Fichier : [`classes/storages/elementManager.py`](../../../classes/storages/elementManager.py) · Hérite de : `MainClass`

```text
class contained all basic information/functionality of the managers which keep elements in a storage (devices, domiciles, scenarios...)

    a manager keeps its elements in an ElementStorage, given to open: another storage (database...) does not change the managers
    each change gives an event, written in the log of the manager and given to on_event

    example:
        class MyManager(DomicileManager):
            def on_event(self, event):
                print(event.event)
```

**Paramètres de création ajoutés par cette classe**

- `managerName: str = ''`
- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `managerName` | oui | name of the manager, written in its log (str) |
| `logFilePath` | oui | path of the log where the events are written, "" for write nothing (str) |
| `managerIsOpen` | non | allow to know if the manager received its storage, see open (bool) |

**Méthodes ajoutées par cette classe**

#### `open`

```python
open(storage: ElementStorage)
```

```text
choose where the elements are kept
```

Renvoie : bool (False if the class is locked or if the storage is not ready)

#### `is_available`

```python
is_available()
```

```text
know if the elements can be read now
```

Renvoie : bool

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error of the manager: written again for react to them (send them to the other programs...)
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the manager: a daughter adds its own events
(imported here and not at the beginning of the file: these events import the class ElementManager)
```

Renvoie : dict ({name of the operation: class of the event})

#### `get_event_text`

```python
get_event_text(event: Event)
```

```text
get the text of an event written in the log: a daughter adds the name of its element
```

Renvoie : str

#### `emit_event`

```python
emit_event(event: Event)
```

```text
write an event in the log, then give it to on_event
(an error in the on_event of a mod never stops the manager: it is only written in the log)
```

Renvoie : bool (False if on\_event failed)

#### `emit_manager_event`

```python
emit_manager_event(operation: str, subEvent: str = '')
```

```text
create an event about the manager and emit it
(operation: key of get_event_classes, example: "opened")
```

Renvoie : bool

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the manager
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the manager has no log, or if the log can not be written)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ElementStorage

Fichier : [`classes/storages/elementStorage.py`](../../../classes/storages/elementStorage.py) · Hérite de : `MainClass`

```text
class which keeps elements (domiciles, devices...), in the memory of the program

    an element is a dict with a key "uuid" (str): the storage does not look at the other keys, the manager which uses it builds its instances

    everything is lost at the end of the program: for keep the elements, a daughter writes them somewhere (see EncryptedElementStorage)

    for write a daughter, two ways:
        one file or one text: write again read_data, write_data and is_ready
        a database: write again is_ready, read_elements, read_element, save_element, change_element and remove_element

    no method raises an exception, they return None or False if the elements can not be read or written
```

**Paramètres de création ajoutés par cette classe**

- `storageName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `storageName` | oui | name of the storage, written in its events, example: "domiciles" (str) |
| `storageIsOpen` | non | allow to know if the storage was opened (bool) |

**Méthodes ajoutées par cette classe**

#### `is_ready`

```python
is_ready()
```

```text
know if the elements can be read and written now
```

Renvoie : bool

#### `read_data`

```python
read_data()
```

```text
read all the elements
```

Renvoie : dict ({"elements": list(dict)}, None if they can not be read)

#### `write_data`

```python
write_data(data: dict)
```

```text
write all the elements
```

Renvoie : bool

#### `get_data_version`

```python
get_data_version()
```

```text
know if the elements changed since the last reading, without reading them again
(a daughter can write it again: the version must be different after each change, even by another program)
```

Renvoie : str (None if the storage can not know it: the elements must be read again)

#### `change_data`

```python
change_data(method, *values)
```

```text
read the data, change it and write it, without another change at the same time
(method: it receives the data then the values, and returns True if the data must be written)
```

Renvoie : bool (False if nothing is written)

#### `read_elements`

```python
read_elements()
```

```text
read the elements, in the order of their creation
```

Renvoie : list(dict) (None if they can not be read: it does not mean that there is no element)

#### `read_element`

```python
read_element(elementUuid: str)
```

```text
read one element
```

Renvoie : dict (None if it does not exist or if it can not be read)

#### `save_element`

```python
save_element(element: dict)
```

```text
add an element, or replace the one with the same uuid
```

Renvoie : bool

#### `change_element`

```python
change_element(elementUuid: str, method)
```

```text
read an element, change it and write it, without another change at the same time
(method: it receives a copy of the element and returns the element to write, None for write nothing)
```

Renvoie : bool (False if the element does not exist or if nothing is written)

#### `remove_element`

```python
remove_element(elementUuid: str)
```

```text
remove an element
```

Renvoie : bool (False if the element does not exist)

#### `put_element`

```python
put_element(data: dict, element: dict)
```

```text
method used by save_element for change the data
```

Renvoie : bool

#### `modify_element`

```python
modify_element(data: dict, elementUuid: str, method)
```

```text
method used by change_element for change the data
```

Renvoie : bool

#### `take_element`

```python
take_element(data: dict, elementUuid: str)
```

```text
method used by remove_element for change the data
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## HomeAutomationDevice

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDevice.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDevice.py) · Hérite de : `MainClass`

```text
class mother of all the devices of the domicile (light, relay, socket...): it contains what they all have in common

    the class only describes the device, it never speaks to it:
        the program which controls the devices sends the orders with the protocol of the device (Z-Wave, relay, wifi...)
        a device can change its protocol without changing its class

    example, a relay which opens a door:
        relay = HomeAutomationDevice(homeAutomationDeviceName="relay of the entrance", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_DOOR_OPENING, homeAutomationDeviceProtocolName="gpio", homeAutomationDeviceAddress="17", readOnly=False)

        if relay.is_usable() and relay.has_role(HOME_AUTOMATION_ROLE_DOOR_OPENING):
            ...

    example, a lamp whose brightness can be changed:
        lamp = HomeAutomationDevice(homeAutomationDeviceName="ceiling", readOnly=False)
        lamp.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False))

        lamp.request_value("brightness", 50)    -> asked by the user
        lamp.get_waiting_values()               -> read by the protocol, which sends them to the lamp
        lamp.confirm_value("brightness", 50)    -> the lamp has answered

    example of mod, a pump which knows its flow:
        class GardenPump(HomeAutomationDevice):
            @property
            def flow(self):
                return self.extraData.get("flow", 0)
```

**Paramètres de création ajoutés par cette classe**

- `homeAutomationDeviceName: str = ''`
- `homeAutomationDeviceRole: str = ''`
- `homeAutomationDeviceDomicileId: str = ''`
- `homeAutomationDevicePlaceId: str = ''`
- `homeAutomationDeviceProtocolName: str = ''`
- `homeAutomationDeviceAddress: str = ''`
- `homeAutomationDeviceEngineName: str = ''`
- `homeAutomationDeviceManufacturer: str = ''`
- `homeAutomationDeviceModel: str = ''`
- `homeAutomationDeviceIsReachable: bool = False`
- `homeAutomationDeviceLastSeenDatetime: datetime.datetime = None`
- `homeAutomationDeviceValues: list = None`
- `homeAutomationDeviceProtocolDevice: classes.homeAutomation.protocolDevices.protocolDevice.ProtocolDevice = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `homeAutomationDeviceName` | oui | name of the device, chosen by the user, "" if it is unknown (str) |
| `homeAutomationDeviceRole` | oui | what the device does in the domicile, for example a relay which opens a door, "" if it is unknown (str (see HOME\_AUTOMATION\_ROLES in globalValues, any other text is accepted)) |
| `homeAutomationDeviceDomicileId` | oui | identifier of the domicile where the device is (its uuid, not its attribute id), "" if it is unknown (str) |
| `homeAutomationDevicePlaceId` | oui | identifier of the place where the device is, a room or an exterior (its uuid, not its attribute id), "" if it is unknown (str) |
| `homeAutomationDeviceProtocolName` | oui | name of the protocol used for speak to the device, "" if it is unknown (str) |
| `homeAutomationDeviceAddress` | oui | address of the device in its protocol (number of a node, pin of a relay, ip address...), "" if it is unknown, it is never written in an event (str) |
| `homeAutomationDeviceEngineName` | oui | name on the network of the program which controls the device, "" if it is unknown (str) |
| `homeAutomationDeviceManufacturer` | oui | manufacturer of the device, "" if it is unknown (str) |
| `homeAutomationDeviceModel` | oui | model of the device, "" if it is unknown (str) |
| `homeAutomationDeviceIsReachable` | oui | allow to know if the device answers, False as long as it has not been seen (bool) |
| `homeAutomationDeviceLastSeenDatetime` | oui | datetime of the last answer of the device, in UTC (datetime (None: never seen)) |
| `homeAutomationDeviceLastSeenDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str ("": never seen)) |
| `homeAutomationDeviceValues` | oui | values of the device (brightness, color, internal settings...), in the order of their addition, the list is a copy: use add\_value and remove\_value for change it (list(HomeAutomationDeviceValue)) |
| `homeAutomationDeviceProtocolDevice` | oui | what is only useful to the protocol of the device: sleep, firmware, security... (ProtocolDevice, or a daughter like ZwaveDevice (None: nothing is known)) |

**Méthodes ajoutées par cette classe**

#### `convert_device_datetime` *(statique)*

```python
convert_device_datetime(value: datetime)
```

```text
convert a datetime of the device in UTC, a datetime without timezone is in the local time of the computer
```

Renvoie : datetime (None if the datetime is unknown)

#### `create_basic_values` *(statique)*

```python
create_basic_values()
```

```text
create the values that all the devices of the class have, written again by the daughters
(a value that a real device does not have can be removed with remove_value)

    example of mod:
        class GardenPump(OnOffControllableDevice):
            @staticmethod
            def create_basic_values():
                return OnOffControllableDevice.create_basic_values() + [HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="flow", readOnly=False)]
```

Renvoie : list(HomeAutomationDeviceValue)

#### `add_missing_values` *(statique)*

```python
add_missing_values(values: list, basicValues: list)
```

```text
complete a list of values: a basic value is only added if the list does not have its key yet
(the lists given are not modified)
```

Renvoie : list(HomeAutomationDeviceValue) (the first list as it is if it is not conform)

#### `get_value_class` *(statique)*

```python
get_value_class(valueClassName: str)
```

```text
get a class of value from its name: HomeAutomationDeviceValue, or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_value_classes_names` *(statique)*

```python
get_value_classes_names(value: HomeAutomationDeviceValue)
```

```text
get the name of the class of a value, then the names of its mothers until HomeAutomationDeviceValue
(they are saved with the value: if the class of a mod is not found, the value is loaded with the first known mother)
```

Renvoie : list(str)

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(HomeAutomationDeviceDiffChecked replaces their values. Written again by a daughter or a mod which has other private informations)
```

Renvoie : list(str)

#### `get_protocol_device_class` *(statique)*

```python
get_protocol_device_class(protocolDeviceClassName: str)
```

```text
get a class of ProtocolDevice from its name: ProtocolDevice, or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `is_usable`

```python
is_usable()
```

```text
know if an order can be sent to the device: it is active and it answers
```

Renvoie : bool

#### `has_role`

```python
has_role(role: str)
```

```text
know if the device has a role

    example:
        device.has_role(HOME_AUTOMATION_ROLE_DOOR_OPENING)
```

Renvoie : bool (False if the role of the device is unknown)

#### `get_control_right`

```python
get_control_right()
```

```text
get the right that a user needs for give an order to the device, chosen by its role
(written again by the devices whose class is enough: a lock always needs the right to open the doors)
```

Renvoie : str (see USER\_RIGHTS in globalValues)

#### `get_state_events`

```python
get_state_events(key: str, oldContent, newContent)
```

```text
method used by HomeAutomationDeviceManager when a content changes, for know which other events describe the change (light turned on, motion detected...)
```

Renvoie : list(str) (keys of get\_event\_classes of HomeAutomationDeviceManager, \[\] for only have the event of the value)

#### `is_momentary_value`

```python
is_momentary_value(key: str)
```

```text
method used by HomeAutomationDeviceManager for know if a value is an action and not a state, a button pressed for example
(two identical actions are two events: the same button pressed twice)
```

Renvoie : bool

#### `have_value`

```python
have_value(key: str)
```

```text
check if the device has a value
```

Renvoie : bool

#### `get_value`

```python
get_value(key: str)
```

```text
get a value from its key
(the value is the one of the device and can be modified, except if the device is locked: it is then a copy)

    example:
        device.get_value("brightness")
```

Renvoie : HomeAutomationDeviceValue (None if the device does not have it)

#### `get_writable_values`

```python
get_writable_values()
```

```text
get the values that the user can change, for example for show them on a page of settings
```

Renvoie : list(HomeAutomationDeviceValue) (\[\] if there is none)

#### `get_attributes_values`

```python
get_attributes_values(places: list = None)
```

```text
get the attributes that the user can change, written like values: the same page can show both
(the key of each value is the name of the attribute, for update_device of HomeAutomationDeviceManager)
(written again by the daughters, and by the mods, for add their own attributes)
    - places: places proposed for the device (list(Place)), None for not propose to move it

    example:
        device.get_attributes_values(domicile.domicilePlaces)
```

Renvoie : list(HomeAutomationDeviceValue) (they are not in the values of the device)

#### `create_text_attribute`

```python
create_text_attribute(attributeName: str)
```

```text
method used by get_attributes_values for describe an attribute which is a short text
```

Renvoie : HomeAutomationDeviceTextValue

#### `create_number_attribute`

```python
create_number_attribute(attributeName: str, unit: str = '')
```

```text
method used by get_attributes_values for describe an attribute which is a positive number
```

Renvoie : HomeAutomationDeviceNumberValue

#### `create_choice_attribute`

```python
create_choice_attribute(attributeName: str, proposedTexts: list)
```

```text
method used by get_attributes_values for describe an attribute chosen in a list
(the text of the device is added if it is not in the list: a mod can use its own ones)
```

Renvoie : HomeAutomationDeviceChoiceValue

#### `get_waiting_values`

```python
get_waiting_values()
```

```text
get the values asked and not yet confirmed by the device: the protocol reads them for know what to send
```

Renvoie : list(HomeAutomationDeviceValue) (\[\] if there is none)

#### `get_values_contents`

```python
get_values_contents()
```

```text
get the contents of all the values, for example for write them in a log or in an event: the secret ones are hidden

    example:
        {"brightness": {"confirmed": 20, "requested": 50}, "code": {"confirmed": "hidden", "requested": "hidden"}}
```

Renvoie : dict (the keys are the keys of the values)

#### `add_value`

```python
add_value(value: HomeAutomationDeviceValue)
```

```text
add a value at the end of the values
```

Renvoie : bool (False if the class is locked, if the value is not conform or has no key, or if its key is already used)

#### `remove_value`

```python
remove_value(key: str)
```

```text
remove a value from its key
```

Renvoie : bool (False if the class is locked or if the device does not have the value)

#### `request_value`

```python
request_value(key: str, content)
```

```text
ask a new content for a value of the device: it is waiting until the device confirms it
(the class does not send anything: the protocol of the device reads the waiting values)

    example:
        device.request_value("brightness", 50)
```

Renvoie : bool (False if the device or the value is locked, if the device does not have the value or if it does not accept the content)

#### `cancel_request`

```python
cancel_request(key: str)
```

```text
forget the content asked for a value of the device
```

Renvoie : bool (False if the device or the value is locked, if the device does not have the value or if nothing is asked)

#### `confirm_value`

```python
confirm_value(key: str, content)
```

```text
note the content of a value given by the device
```

Renvoie : bool (False if the device or the value is locked, if the device does not have the value or if the content does not have the awaited type)

#### `set_reachable`

```python
set_reachable()
```

```text
note that the device answers, now
```

Renvoie : bool (False if the class is locked)

#### `set_unreachable`

```python
set_unreachable()
```

```text
note that the device does not answer anymore: the datetime of its last answer is kept
```

Renvoie : bool (False if the class is locked)

#### `link_protocol_device`

```python
link_protocol_device(protocolDevice: ProtocolDevice)
```

```text
write the ProtocolDevice of the device: a device without protocol takes its protocol
```

Renvoie : None

#### `get_protocol_device_record`

```python
get_protocol_device_record(excludeChecksum: bool = False)
```

```text
method used by to_dict for get the ProtocolDevice and the names of its classes
```

Renvoie : dict (None if there is no ProtocolDevice)

#### `restore_protocol_device`

```python
restore_protocol_device(record: dict)
```

```text
build again the ProtocolDevice from its record, with the first of its classes which is known, an exception is raised if a data is bad
(the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the device from being loaded)
```

Renvoie : bool

#### `restore_values`

```python
restore_values(valuesData: list)
```

```text
build again the values from their data (given by to_dict), an exception is raised if a data is bad
```

Renvoie : bool

#### `restore_value`

```python
restore_value(valueClassesNames: list, valueData: dict)
```

```text
build again one value, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the device from being loaded)
```

Renvoie : HomeAutomationDeviceValue (an exception is raised if a data of the value is bad, or if no class is known)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceValue

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceValue.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceValue.py) · Hérite de : `MainClass`

```text
class mother of all the values of a device: brightness, color, internal setting...

    a value has two contents:
        the value asked by the user (homeAutomationDeviceValueRequested)
        the value given by the device (homeAutomationDeviceValueConfirmed)

    example, a siren which has a list of sounds:
        sound = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="sound", homeAutomationDeviceValueName="sound of the siren", homeAutomationDeviceValueChoices=[{"value": 1, "name": "bell"}, {"value": 2, "name": "alarm"}], homeAutomationDeviceValueIsWritable=True, readOnly=False)

        sound.request_value(2)
        sound.is_waiting()          -> True
        sound.confirm_value(2)
        sound.is_waiting()          -> False
        sound.get_choice_name(2)    -> "alarm"

    example of mod, a value which only accepts even numbers:
        class EvenValue(HomeAutomationDeviceValue):
            @staticmethod
            def check_value_type_conformity(value):
                return HomeAutomationDeviceValue.check_value_type_conformity(value) and type(value) is int and value % 2 == 0
```

**Paramètres de création ajoutés par cette classe**

- `homeAutomationDeviceValueKey: str = ''`
- `homeAutomationDeviceValueName: str = ''`
- `homeAutomationDeviceValueConfirmed=None`
- `homeAutomationDeviceValueRequested=None`
- `homeAutomationDeviceValueChoices: list = None`
- `homeAutomationDeviceValueIsReadable: bool = True`
- `homeAutomationDeviceValueIsWritable: bool = False`
- `homeAutomationDeviceValueIsSecret: bool = False`
- `homeAutomationDeviceValueIsAdvanced: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `homeAutomationDeviceValueKey` | non | technical name of the value, given by the protocol, unique in the device, it never changes, "" if it is unknown (str) |
| `homeAutomationDeviceValueName` | oui | name of the value, shown to the user, "" if it is unknown (str) |
| `homeAutomationDeviceValueConfirmed` | oui | last value given by the device (bool, int, float or str (None: unknown)) |
| `homeAutomationDeviceValueRequested` | oui | value asked by the user and not yet confirmed by the device (bool, int, float or str (None: nothing is asked)) |
| `homeAutomationDeviceValueChoices` | oui | only values accepted by the device, with the name shown to the user, example: \[{"value": 0, "name": "off"}, {"value": 1, "name": "blinking"}\] (list(dict) (\[\]: no list of choices)) |
| `homeAutomationDeviceValueIsReadable` | oui | allow to know if the device gives this value (bool) |
| `homeAutomationDeviceValueIsWritable` | oui | allow to know if the user can change this value, False by default (bool) |
| `homeAutomationDeviceValueIsSecret` | oui | allow to know if the value must be hidden (code of a door...), it is then never in the text of the class (bool) |
| `homeAutomationDeviceValueIsAdvanced` | oui | allow to know if the value is an internal setting, to show only to an experienced user (bool) |

**Méthodes ajoutées par cette classe**

#### `compare_values` *(statique)*

```python
compare_values(firstValue, secondValue)
```

```text
check if two values are the same
(for python True == 1: here they are different, but 20 and 20.0 are the same)
```

Renvoie : bool

#### `request_value`

```python
request_value(value)
```

```text
ask a new value: it is waiting until the device confirms it
(the class does not send anything: the protocol of the device reads the value asked)
```

Renvoie : bool (False if the class is locked, if the value can not be changed or if the device does not accept it)

#### `cancel_request`

```python
cancel_request()
```

```text
forget the value asked
```

Renvoie : bool (False if the class is locked or if nothing is asked)

#### `cancel_impossible_request`

```python
cancel_impossible_request()
```

```text
forget the value asked if the device does not accept it anymore, called when the rules of the value change
```

Renvoie : bool (True if a request is cancelled)

#### `confirm_value`

```python
confirm_value(value)
```

```text
note the value given by the device: if it is the value asked, nothing is waiting anymore
(only the type is checked: a device can give a value out of its choices, and it is right)
```

Renvoie : bool (False if the class is locked or if the value does not have the awaited type)

#### `is_waiting`

```python
is_waiting()
```

```text
know if a value is asked and not yet confirmed by the device
```

Renvoie : bool

#### `get_choice_name`

```python
get_choice_name(value)
```

```text
get the name of a choice from its value
```

Renvoie : str ("" if there is no such choice)

#### `get_hidden_attributes_names`

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are not written in an event: the contents of a secret value
(HomeAutomationDeviceValueDiffChecked replaces their values. Written again by a daughter or a mod which has other private informations)
```

Renvoie : list(str) (\[\] if the value is not secret)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## Place

Fichier : [`classes/homeAutomation/domiciles/places/place.py`](../../../classes/homeAutomation/domiciles/places/place.py) · Hérite de : `MainClass`

```text
class mother of all the places of a domicile (rooms, exteriors): it contains what they all have in common

    the place does not know its devices: each device keeps the placeId of its place
        (the link is written in only one place: the place and the device can not contradict each other)
        the place can change its name without losing its devices, its placeId does not change

    daughters:
        Room: room of the domicile, with its floor
        Exterior: place outside (garden, terrace...)

    example of mod, a new sort of place:
        class Boat(Place):
            @property
            def harbour(self):
                return self.extraData.get("harbour", "")

        domicile.add_place(Boat(placeName="voilier", extraData={"harbour": "Brest"}))
```

**Paramètres de création ajoutés par cette classe**

- `placeName: str = ''`
- `placeType: str = ''`
- `placeLength: float = None`
- `placeWidth: float = None`
- `placeHeight: float = None`
- `placePlanFile: str = ''`
- `placeModelFile: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `placeId` | non | identifier of the place, it is its uuid: the devices keep it (str) |
| `placeName` | oui | name of the place, chosen by the user, "" if it is unknown (str) |
| `placeType` | oui | type of the place, one of ROOM\_TYPES, of EXTERIOR\_TYPES, or an other text, "" if it is unknown (str) |
| `placeLength` | oui | length of the place in meters (float (None: unknown)) |
| `placeWidth` | oui | width of the place in meters (float (None: unknown)) |
| `placeHeight` | oui | height of the place in meters (float (None: unknown)) |
| `placeSurface` | non | length x width, in square meters (float (None: a dimension is unknown)) |
| `placeVolume` | non | length x width x height, in cubic meters (float (None: a dimension is unknown)) |
| `placePlanFile` | oui | file of the plan of the place, for show it later in 2D, "" if there is none (str) |
| `placeModelFile` | oui | file of the model of the place, for show it later in 3D, "" if there is none (str) |

**Méthodes ajoutées par cette classe**

#### `convert_dimension` *(statique)*

```python
convert_dimension(dimension)
```

```text
convert a conform dimension in float: 4 and 4.0 are the same dimension
```

Renvoie : float (None if the dimension is unknown)

#### `have_type`

```python
have_type(placeType: str)
```

```text
check if the place has a specific type

    example:
        place.have_type(ROOM_TYPE_KITCHEN)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## Protocol

Fichier : [`classes/homeAutomation/protocols/protocol.py`](../../../classes/homeAutomation/protocols/protocol.py) · Hérite de : `MainClass`

```text
class mother of the protocols: Z-Wave, Zigbee, wifi... It makes the link between the real devices and the HomeAutomationDeviceManager
    (a daughter only writes three methods: connect, disconnect and execute_send. It calls receive_value, receive_sign, lose_device and lose_connection when its hardware speaks)
    (a protocol is disabled by default: the user chooses the ones that he wants, see activate and disable)
    (the keys of the network and the addresses of the devices are never written in the events, in the log or in the text of the class)
    (there are no events for each protocol: the daughters use the ones of Protocol)

    example:
        class GardenProtocol(Protocol):    -> written by a mod
            def connect(self):
                self.radio = GardenRadio(onMessage=self.on_message)
                return self.radio.open()

            def disconnect(self):
                self.radio.close()

            def execute_send(self, device, key, content, address, partAddress=""):
                return self.radio.send(address, key, content)

            def on_message(self, address, key, content):    -> called by the radio
                self.receive_value(address, key, content)

        protocol = GardenProtocol(protocolName="garden", readOnly=False)
        protocol.set_device_manager(manager)
        protocol.activate()
        protocol.start()

    example of a protocol which can search new devices:
        class GardenProtocol(Protocol):
            def execute_start_search(self, duration):
                return self.radio.accept_new_devices(True)

            def execute_stop_search(self):
                self.radio.accept_new_devices(False)

            def on_new_device(self, address, model):    -> called by the radio
                self.receive_new_device(Relay(homeAutomationDeviceName="pump", homeAutomationDeviceAddress=address, homeAutomationDeviceModel=model, readOnly=False))

        protocol.start_search()
        device = protocol.get_new_devices()[0]
        protocol.accept_new_device(device.uuid, {"homeAutomationDeviceName": "garden pump", "homeAutomationDevicePlaceId": garden.placeId})
```

**Paramètres de création ajoutés par cette classe**

- `protocolName: str = ''`
- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `protocolName` | oui | name of the protocol, the same as the homeAutomationDeviceProtocolName of its devices, example: "zwave" (str) |
| `protocolStatus` | non | what the protocol does now: stopped, starting, started, stopping or connectionLost, never saved (str) |
| `protocolIsStarted` | non | allow to know if the protocol is connected to its hardware (bool) |
| `protocolNeedsStart` | non | allow to know if the protocol must be started again: its start failed or its connection is lost, and nobody stopped it, see ProtocolMonitor (bool) |
| `protocolIsSearching` | non | allow to know if the protocol searches new devices now, see start\_search (bool) |
| `logFilePath` | oui | path of the log of the protocol, "" for no log (str) |

**Méthodes ajoutées par cette classe**

#### `get_protocol_device_class` *(statique)*

```python
get_protocol_device_class()
```

```text
get the class which describes the devices of the protocol, written again by the daughters: ZwaveDevice for Z-Wave
```

Renvoie : class (ProtocolDevice, or one of its daughters)

#### `connect`

```python
connect()
```

```text
work of the protocol at its start: open the USB key, the radio, the connection... Written again by each protocol
(an exception is accepted: the protocol does not start and disconnect is called)
```

Renvoie : bool (True if the hardware is ready, False in the mother: it has no hardware)

#### `disconnect`

```python
disconnect()
```

```text
work of the protocol at its stop: close what connect opened. Written again by each protocol
(it is called after a connect which failed too: a part of the hardware can be open)
```

Renvoie : None (an exception says that the hardware can not be closed)

#### `execute_send`

```python
execute_send(device: HomeAutomationDevice, key: str, content, address: str, partAddress: str = '')
```

```text
work of the protocol for send an order to a real device. Written again by each protocol
(the answer of the device comes after, with receive_value: this method only says if the order left)

    parameters:
        device: device which receives the order, or the part of a MultiDevice (HomeAutomationDevice)
        key: key of the value, example: "brightness" (str)
        content: content asked, it can be secret: never write it in a log
        address: address of the real device (str)
        partAddress: number of the part in its device, "" if the device has no part: endpoint for Z-Wave (str)
```

Renvoie : bool (True if the order is sent, False in the mother)

#### `execute_start_search`

```python
execute_start_search(duration: float)
```

```text
work of the protocol for accept new devices. Written again by the protocols which can search
(each device found is given to receive_new_device, even after the end of the search if it needs time for present itself)
(duration: in seconds, only for information: the protocol stops the search alone)
```

Renvoie : bool (True if the hardware searches, False in the mother)

#### `execute_stop_search`

```python
execute_stop_search()
```

```text
work of the protocol for not accept new devices anymore. Written again with execute_start_search
(it is called after an execute_start_search which failed too)
```

Renvoie : None (an exception says that the hardware still searches)

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error of the protocol: written again for react to them (warn the user, start again...)
(it can be called by the thread of the hardware)
```

Renvoie : None

#### `set_device_manager`

```python
set_device_manager(deviceManager: HomeAutomationDeviceManager)
```

```text
give to the protocol the manager of the devices, it is never saved with the protocol
```

Renvoie : bool (False if the class is locked, if the protocol is not stopped, or if it is not a HomeAutomationDeviceManager)

#### `get_device_manager`

```python
get_device_manager()
```

```text
get the manager of the devices used by the protocol
```

Renvoie : HomeAutomationDeviceManager (None if it is not given)

#### `set_protocol_manager`

```python
set_protocol_manager(protocolManager=None)
```

```text
method used by a ProtocolManager for receive the events of the protocol (None: nobody follows them anymore)
```

Renvoie : None

#### `get_start_refusal`

```python
get_start_refusal()
```

```text
know why the protocol can not start now
```

Renvoie : str ("" if it can start)

#### `start`

```python
start()
```

```text
start the protocol: it opens its hardware, then its devices can speak
(after a lost connection, start opens the hardware again)
```

Renvoie : bool (False if the class is locked, if the protocol is disabled or already started, or if its hardware does not answer)

#### `stop`

```python
stop()
```

```text
stop the protocol: its hardware is closed, and its devices do not answer anymore
(if its last start failed, there is nothing to close: it is only not started again by the ProtocolMonitor)
```

Renvoie : bool (False if the class is locked, if the protocol is not started, or if its hardware can not be closed: stop can be called again)

#### `close_connection`

```python
close_connection()
```

```text
method used by start and stop for close the hardware: an exception of disconnect never stops the program
```

Renvoie : str ("" if the hardware is closed, the name of the exception if it is not)

#### `accepts_device`

```python
accepts_device(device: HomeAutomationDevice)
```

```text
know if a device belongs to the protocol, and if its address is possible with this protocol
```

Renvoie : bool

#### `get_devices`

```python
get_devices()
```

```text
get the devices of the protocol, in the order of the alphabet: a MultiDevice is only one device
```

Renvoie : list(HomeAutomationDevice) (\[\] if there is no manager)

#### `get_device`

```python
get_device(address: str, partAddress: str = '')
```

```text
get a device from its address, or one of its parts
(partAddress: number of the part in the device, "" for the device itself)
```

Renvoie : HomeAutomationDevice (None if the address or the part is unknown)

#### `can_search`

```python
can_search()
```

```text
know if the protocol can search new devices
```

Renvoie : bool (False if execute\_start\_search is not written by the protocol)

#### `get_search_refusal`

```python
get_search_refusal(duration: float = 0)
```

```text
know why the search can not start now
```

Renvoie : str ("" if it can start)

#### `start_search`

```python
start_search(duration: float = 0)
```

```text
search new devices, the search stops alone at the end of the duration
(each device found gives the event ProtocolNewDeviceFound, then waits in get_new_devices for the choice of the user)
(duration: in seconds, PROTOCOL_MAX_SEARCH_DURATION maximum)
```

Renvoie : bool (False if the class is locked, if the search is refused, or if the hardware does not start it)

#### `stop_search`

```python
stop_search()
```

```text
stop the search before the end of its duration
```

Renvoie : bool (False if the class is locked, if there is no search, or if the hardware still searches: stop\_search can be called again)

#### `end_search`

```python
end_search(searchNumber: int)
```

```text
method called at the end of the duration of a search
```

Renvoie : None

#### `close_search`

```python
close_search(subEvent: str = '', searchNumber: int = 0)
```

```text
method used by stop, stop_search and end_search for stop the search of the hardware
(searchNumber: only stop this search, 0: stop the current one)
```

Renvoie : bool (False if there is no search, or if the hardware still searches)

#### `stop_hardware_search`

```python
stop_hardware_search()
```

```text
method used by start_search and close_search for stop the search of the hardware: an exception never stops the program
```

Renvoie : str ("" if the search is stopped, the name of the exception if it is not)

#### `forget_search`

```python
forget_search()
```

```text
method used when the hardware is closed or lost: there is no search anymore
```

Renvoie : bool (True if there was a search)

#### `get_new_devices`

```python
get_new_devices()
```

```text
get the devices found, which wait for the choice of the user
(they are never saved, and they are forgotten when the protocol stops)
```

Renvoie : list(HomeAutomationDevice)

#### `get_new_device`

```python
get_new_device(deviceUuid: str)
```

```text
get a device found from its uuid
```

Renvoie : HomeAutomationDevice (None if it is unknown)

#### `accept_new_device`

```python
accept_new_device(deviceUuid: str, updateData: dict = None)
```

```text
method used when the user wants a device found: it receives its name, its place... then the manager of the devices saves it

    example:
        protocol.accept_new_device(device.uuid, {"homeAutomationDeviceName": "garden pump", "homeAutomationDevicePlaceId": garden.placeId})
```

Renvoie : bool (False if the device is unknown, if a value is bad, or if the manager refuses it: the device still waits)

#### `refuse_new_device`

```python
refuse_new_device(deviceUuid: str)
```

```text
method used when the user does not want a device found: it is not given anymore until the next search
(the device stays in the network of the hardware, if it joined it)
```

Renvoie : bool (False if the class is locked, or if the device is unknown)

#### `forget_new_devices`

```python
forget_new_devices()
```

```text
method used at the stop of the protocol: the devices found are forgotten, the hardware gives them again if it still sees them
```

Renvoie : None

#### `send_value`

```python
send_value(deviceUuid: str, key: str)
```

```text
send to a device the content asked with the request_value of the manager
(the content is only confirmed when the device answers, see receive_value)
```

Renvoie : bool (False if the protocol is not started, if the device or the value is unknown, if nothing is asked, or if the order did not leave)

#### `send_waiting_values`

```python
send_waiting_values()
```

```text
send all the contents asked and not yet confirmed, for example after a start
(an order already sent whose answer is not come yet is sent again)
```

Renvoie : bool (False if the protocol is not started, or if at least one order did not leave)

#### `is_listening`

```python
is_listening()
```

```text
know if the messages of the hardware are accepted: a device can speak before the end of the start
```

Renvoie : bool

#### `receive_value`

```python
receive_value(address: str, key: str, content, partAddress: str = '')
```

```text
method called when a device gives a content: the manager notes it and creates the events (light turned on, motion detected...)

    example, the second relay of the device 12 is on:
        self.receive_value("12", "on", True, "2")
```

Renvoie : bool (False if the protocol is stopped, if the device or the value is unknown, or if the content does not have the awaited type)

#### `receive_new_device`

```python
receive_new_device(device: HomeAutomationDevice)
```

```text
method called when the hardware finds a device: it waits for the choice of the user
(the device has its address, and the best class for it: LightBulb, Relay, MultiSensor... Its name must never contain its address: it is in the events)
(a device can be given several times: it is only signaled the first time)
```

Renvoie : bool (False if the protocol is stopped, if the device is not conform, already known or refused by the user, or if too many devices wait)

#### `receive_sign`

```python
receive_sign(address: str)
```

```text
method called when a device gives a sign without content: it answers
```

Renvoie : bool (False if the protocol is stopped, or if the device is unknown)

#### `lose_device`

```python
lose_device(address: str)
```

```text
method called when a device does not answer anymore
```

Renvoie : bool (False if the protocol is stopped, or if the device is unknown)

#### `lose_connection`

```python
lose_connection(reason: str = '')
```

```text
method called when the hardware disappears: USB key removed, server stopped... All the devices do not answer anymore, start opens the hardware again
(reason: short text written in the event, never an address)
```

Renvoie : bool (False if the protocol is not started)

#### `lose_devices`

```python
lose_devices(reason: str)
```

```text
method used when the protocol does not hear its devices anymore: the manager then refuses the orders that nobody would receive
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the protocol: a daughter can add its own events
(imported here and not at the beginning of the file: these events import the class Protocol)
```

Renvoie : dict ({name of the operation: class of the event})

#### `get_event_text`

```python
get_event_text(event: Event)
```

```text
get the text of an event written in the log, with the name of the device and the key of the value
```

Renvoie : str

#### `emit_event`

```python
emit_event(event: Event)
```

```text
write an event in the log, then give it to on_event and to the ProtocolManager which has the protocol
(an error in the on_event of a mod never stops the protocol: it is only written in the log)
```

Renvoie : bool (False if on\_event failed)

#### `emit_protocol_event`

```python
emit_protocol_event(operation: str, subEvent: str = '', oldStatus: str = '', newStatus: str = '')
```

```text
create an event about the status of the protocol and emit it
(operation: key of get_event_classes, example: "started")
```

Renvoie : bool (False if on\_event failed)

#### `emit_search_event`

```python
emit_search_event(operation: str, subEvent: str = '', duration: float = 0)
```

```text
create an event about the search of new devices and emit it
(duration: written in the extraData of the event, in seconds. 0: nothing is written)
```

Renvoie : bool (False if on\_event failed)

#### `emit_new_device_event`

```python
emit_new_device_event(operation: str, device: HomeAutomationDevice = None, subEvent: str = '')
```

```text
create an event about a device found and emit it: its extraData contains its name, its class and its model, never its address

    example of extraData:
        {"homeAutomationDeviceUuid": "...", "homeAutomationDeviceName": "pump", "homeAutomationDeviceClassName": "Relay", "homeAutomationDeviceManufacturer": "Aeotec", "homeAutomationDeviceModel": "ZW141"}
```

Renvoie : bool (False if on\_event failed)

#### `emit_device_event`

```python
emit_device_event(operation: str, device: HomeAutomationDevice = None, multiDevice: HomeAutomationDevice = None, value: HomeAutomationDeviceValue = None, subEvent: str = '')
```

```text
create an event about an order and emit it: its extraData contains the device, the key and the content, except if the value is secret

    example of extraData:
        {"homeAutomationDeviceUuid": "...", "homeAutomationDeviceName": "lamp", "homeAutomationDeviceValueKey": "on", "homeAutomationDeviceValueContent": True}
```

Renvoie : bool (False if on\_event failed)

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the protocol
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the protocol has no log, or if the log can not be written)

**Méthodes de ses mères réécrites par cette classe** : `disable`, `update`, `to_dict`, `from_dict`

## ProtocolDevice

Fichier : [`classes/homeAutomation/protocolDevices/protocolDevice.py`](../../../classes/homeAutomation/protocolDevices/protocolDevice.py) · Hérite de : `MainClass`

```text
class mother of the classes which describe how a protocol speaks to a device: sleep, firmware, security...
    (it is not a device: the device says what it does, its ProtocolDevice only says what its protocol must know. A relay stays a Relay with Z-Wave, Bluetooth or wifi)
    (the address stays in the device, and the keys of the network stay in the program which controls it: they are never here)
    (there are no events for each protocol: the daughters use the ones of ProtocolDevice)

    example:
        class ZigbeeDevice(ProtocolDevice):    -> written by a mod
            ...

        lamp = LightBulb(homeAutomationDeviceProtocolDevice=ProtocolDevice(protocolDeviceProtocolName="wifi", readOnly=False), readOnly=False)
        lamp.homeAutomationDeviceProtocolName   -> "wifi"
```

**Paramètres de création ajoutés par cette classe**

- `protocolDeviceProtocolName: str = ''`
- `protocolDeviceFirmwareVersion: str = ''`
- `protocolDeviceIsListening: bool = True`
- `protocolDeviceWakeUpInterval: float = 0.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `protocolDeviceProtocolName` | oui | name of the protocol, the same as the one of the device, example: "zwave" (str) |
| `protocolDeviceFirmwareVersion` | oui | version of the program of the device, given by its protocol, "" if it is unknown (str) |
| `protocolDeviceIsListening` | oui | allow to know if the device always listens, False: it sleeps for save its battery, it only receives an order when it wakes up (bool) |
| `protocolDeviceWakeUpInterval` | oui | duration in seconds between two wake ups of a device which sleeps, 0 if it is unknown or if it only wakes up when somebody uses it (float) |

**Méthodes ajoutées par cette classe**

#### `is_secure`

```python
is_secure()
```

```text
know if the messages of the device are protected, written again by the daughters
```

Renvoie : bool (False if it is unknown)

#### `wakes_up_alone`

```python
wakes_up_alone()
```

```text
know if the device sleeps and wakes up regularly, without the help of somebody
```

Renvoie : bool

#### `only_wakes_up_when_used`

```python
only_wakes_up_when_used()
```

```text
know if the device sleeps until somebody uses it, a remote control for example: its silence is normal
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ControllableDevice

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/controllableDevice.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/controllableDevice.py) · Hérite de : `HomeAutomationDevice`

```text
class mother of all the devices which act: switches, relays, lights...
    (a real device can do several things thanks to its values: its class says its main work)
    (with a HomeAutomationDeviceManager, ask the contents with its request_value: it checks that the device answers, and it creates the events)
```

**Méthodes ajoutées par cette classe**

#### `has_waiting_order`

```python
has_waiting_order()
```

```text
know if an order is asked and not yet confirmed by the device
```

Renvoie : bool

#### `cancel_orders`

```python
cancel_orders()
```

```text
forget all the orders which are not confirmed yet
```

Renvoie : bool (True if at least one order is forgotten)

## DeviceScenarioAction

Fichier : [`classes/homeAutomation/scenarios/scenarioActions/deviceScenarioAction.py`](../../../classes/homeAutomation/scenarios/scenarioActions/deviceScenarioAction.py) · Hérite de : `ScenarioAction`

```text
class which describes an order given by a scenario: turn on, turn off, change the brightness or the color...

    the order is asked to the HomeAutomationDeviceManager, like an order of the user
    if a device does not answer, the other devices of the target still receive the order

    a place or the domicile: only the devices of the chosen role which have the value receive the order, the disabled ones are ignored
    (by default only the lights: "turn off everything" must not cut the fridge, and "turn on everything" must not open the doors)

    example, all the lights of the kitchen at 20 %:
        action = DeviceScenarioAction(deviceScenarioActionTargetType="place", deviceScenarioActionTargetId=kitchen.placeId, deviceScenarioActionValueKey="brightness", deviceScenarioActionValueContent=20, readOnly=False)

    security:
        the content can be private (code of a door...): it is never in the text of the class, in a failure or in an event
        it is in to_dict: the scenarios must be saved in an encrypted file
```

**Paramètres de création ajoutés par cette classe**

- `deviceScenarioActionTargetType: str = 'device'`
- `deviceScenarioActionTargetId: str = ''`
- `deviceScenarioActionRole: str = 'lighting'`
- `deviceScenarioActionValueKey: str = 'on'`
- `deviceScenarioActionValueContent=True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `deviceScenarioActionTargetType` | oui | what receives the order (str: device, place, domicile) |
| `deviceScenarioActionTargetId` | oui | uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices of the manager (str) |
| `deviceScenarioActionRole` | oui | role of the devices which receive the order, "" for all the roles, ignored if the target is a device (str) |
| `deviceScenarioActionValueKey` | oui | key of the value to change (str, example: "on", "brightness", "color") |
| `deviceScenarioActionValueContent` | oui | content asked (bool, int, float or str) |

**Méthodes ajoutées par cette classe**

#### `is_target`

```python
is_target(device: HomeAutomationDevice)
```

```text
know if a device of a place or of the domicile must receive the order: good place, good role, and a value which can be changed
```

Renvoie : bool

#### `get_target_devices`

```python
get_target_devices(deviceManager)
```

```text
get the devices which must receive the order, now: a lamp added in the kitchen is found without change of the scenario
```

Renvoie : list(HomeAutomationDevice) (\[\] if there is none)

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `get_needed_rights`, `execute`, `update`, `to_dict`, `from_dict`

## DeviceScenarioCondition

Fichier : [`classes/homeAutomation/scenarios/scenarioConditions/deviceScenarioCondition.py`](../../../classes/homeAutomation/scenarios/scenarioConditions/deviceScenarioCondition.py) · Hérite de : `ScenarioCondition`

```text
class which describes a condition of a scenario on the devices: lamp off, door closed, temperature lower than 18...

    with a place or the domicile, only one device with the good content is enough
    a device which does not answer, or which is disabled, is ignored: its last content can be false now

    example, only if it is cold in the living room:
        condition = DeviceScenarioCondition(deviceScenarioConditionTargetId=thermometer.uuid, deviceScenarioConditionValueKey="measure", deviceScenarioConditionComparison="lower", deviceScenarioConditionValueContent=18, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `deviceScenarioConditionTargetType: str = 'device'`
- `deviceScenarioConditionTargetId: str = ''`
- `deviceScenarioConditionRole: str = ''`
- `deviceScenarioConditionValueKey: str = 'on'`
- `deviceScenarioConditionComparison: str = 'equal'`
- `deviceScenarioConditionValueContent=True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `deviceScenarioConditionTargetType` | oui | what is watched (str: device, place, domicile) |
| `deviceScenarioConditionTargetId` | oui | uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices of the manager (str) |
| `deviceScenarioConditionRole` | oui | role of the watched devices, "" for all the roles, ignored if the target is a device (str) |
| `deviceScenarioConditionValueKey` | oui | key of the watched value (str, example: "on", "detected", "measure", "button1") |
| `deviceScenarioConditionComparison` | oui | comparison between the content of the device and the awaited one (str: equal, different, lower, higher) |
| `deviceScenarioConditionValueContent` | oui | awaited content (bool, int, float or str) |

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `is_fulfilled`, `update`, `to_dict`, `from_dict`

## DeviceScenarioTrigger

Fichier : [`classes/homeAutomation/scenarios/scenarioTriggers/deviceScenarioTrigger.py`](../../../classes/homeAutomation/scenarios/scenarioTriggers/deviceScenarioTrigger.py) · Hérite de : `ScenarioTrigger`

```text
class which describes a trigger of a scenario: a device changes (motion detected, button pressed, temperature too high, door opened...)

    the scenario is launched when the content BECOMES the awaited one: a temperature which goes from 26 to 27 does not launch again "higher than 25"
    (a button is different: each press launches the scenario)

    a content which is secret never launches a scenario: it is not in the events

    example, a motion in the corridor:
        trigger = DeviceScenarioTrigger(deviceScenarioTriggerTargetType="place", deviceScenarioTriggerTargetId=corridor.placeId, deviceScenarioTriggerValueKey="detected", readOnly=False)

    example, a short press on the first button of a remote control:
        trigger = DeviceScenarioTrigger(deviceScenarioTriggerTargetId=remote.uuid, deviceScenarioTriggerValueKey="button1", deviceScenarioTriggerValueContent="shortPress", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `deviceScenarioTriggerTargetType: str = 'device'`
- `deviceScenarioTriggerTargetId: str = ''`
- `deviceScenarioTriggerRole: str = ''`
- `deviceScenarioTriggerValueKey: str = 'on'`
- `deviceScenarioTriggerComparison: str = 'equal'`
- `deviceScenarioTriggerValueContent=True`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `deviceScenarioTriggerTargetType` | oui | what is watched (str: device, place, domicile) |
| `deviceScenarioTriggerTargetId` | oui | uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices of the manager (str) |
| `deviceScenarioTriggerRole` | oui | role of the watched devices, "" for all the roles, ignored if the target is a device (str) |
| `deviceScenarioTriggerValueKey` | oui | key of the watched value (str, example: "on", "detected", "measure", "button1") |
| `deviceScenarioTriggerComparison` | oui | comparison between the content of the device and the awaited one (str: any, equal, different, lower, higher) |
| `deviceScenarioTriggerValueContent` | oui | awaited content, ignored with any (bool, int, float or str) |

**Méthodes ajoutées par cette classe**

#### `is_target`

```python
is_target(device)
```

```text
know if a device is watched
```

Renvoie : bool (False if the device is None)

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `is_triggered`, `update`, `to_dict`, `from_dict`

## DomicileTool

Fichier : [`classes/tools/homeAutomationTools/domicileTool.py`](../../../classes/tools/homeAutomationTools/domicileTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a domicile tool

    (it answers to simple questions about the users: it keeps nothing, and it does not know the accounts, see UserManager)
    (the fingerprints of the passwords are the work of PasswordTool)

    example:
        DomicileTool.get_system_user_name()                 # "senna"
        DomicileTool.check_user_name_conformity("tetrew")   # True
        DomicileTool.get_user_name_key("Tetrew") == DomicileTool.get_user_name_key("tetrew")   # True

        token = DomicileTool.create_session_token()
        fingerprint = DomicileTool.get_token_fingerprint(token)   # the only value to save
```

**Méthodes ajoutées par cette classe**

#### `get_value_text` *(statique)*

```python
get_value_text(value)
```

```text
get the text of a value written in an event

    example:
        4.5 -> "4.5"
```

Renvoie : str ("" for None: the value is not known)

#### `get_domicile_class` *(statique)*

```python
get_domicile_class(className: str)
```

```text
get a class of domicile from its name: Domicile, or one of its daughters written by a mod
```

Renvoie : class (None if the name is unknown)

#### `get_element` *(statique)*

```python
get_element(domicile: Domicile, previousElement: dict = None)
```

```text
get the element of a domicile, written by an ElementStorage
(previousElement: element already saved, None for a new domicile. If the mod which wrote its class is disabled, the values of this mod are kept)
```

Renvoie : dict ({"uuid": str, "domicileClassesNames": list(str), "domicileData": dict}, None if the domicile is not conform)

#### `build_domicile` *(statique)*

```python
build_domicile(element: dict)
```

```text
build again a domicile from its element, it is not locked and its places neither
(class of a mod which is disabled or which fails: the first of its mothers which works is used)
```

Renvoie : Domicile (None if the element is damaged)

#### `compare_domiciles` *(statique)*

```python
compare_domiciles(oldDomicile: Domicile, newDomicile: Domicile)
```

```text
get what changed between two states of the same domicile, its places included
```

Renvoie : list(dict) (\[\] without change, see get\_change)

#### `compare_places` *(statique)*

```python
compare_places(oldPlace: Place, newPlace: Place)
```

```text
get what changed between two states of the same place
```

Renvoie : list(dict) (\[\] without change, see get\_change)

#### `compare_attributes` *(statique)*

```python
compare_attributes(oldData: dict, newData: dict, operations: dict, otherOperation: str, place: Place = None)
```

```text
method used by compare_domiciles and compare_places for compare their data (given by to_dict)
(operations: {name of the attribute: operation}, the other attributes are in only one change, without their values: they can be secret)
```

Renvoie : list(dict) (\[\] without change, see get\_change)

#### `get_change` *(statique)*

```python
get_change(operation: str, attributeName: str, oldValue=None, newValue=None, place: Place = None)
```

```text
describe a change
```

Renvoie : dict ({"operation": str, "attributeName": str, "oldValue": str, "newValue": str, "place": Place (None: change of the domicile)})

## EncryptedElementStorage

Fichier : [`classes/storages/encryptedElementStorage.py`](../../../classes/storages/encryptedElementStorage.py) · Hérite de : `ElementStorage`

```text
class which keeps elements (domiciles, devices...) in an encrypted file

    the file is encrypted with its own key, written beside it: the secret key of the network can be changed without lose the elements
    several programs of the same computer can use the same file: only one changes it at the same time

    example:
        storage = EncryptedElementStorage(storageName="domiciles", storagePath=EncryptedElementStorage.get_storage_path("domiciles", "domiciles.sen"))
        storage.open()
        storage.save_element({"uuid": "...", "name": "Maison"})
```

**Paramètres de création ajoutés par cette classe**

- `storagePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `storagePath` | oui | path of the encrypted file, never written in an event (str) |

**Méthodes ajoutées par cette classe**

#### `get_storage_path` *(statique)*

```python
get_storage_path(folderName: str, fileName: str)
```

```text
get the path of a file of elements, in the folder .senna of the user

    example:
        "/home/tetrew/.senna/domiciles/domiciles.sen"
```

Renvoie : str

#### `lock_file` *(statique)*

```python
lock_file(openedFile)
```

```text
forbid a file to the other programs, until it is closed
```

Renvoie : bool (False if another program uses it)

#### `open`

```python
open(secretKey: str = None)
```

```text
give the key of the file, the first time the folder and the key are created
(secretKey: None for the key written beside the file)
```

Renvoie : bool (False if the key is missing or if the file can not be read with it)

#### `load_key`

```python
load_key()
```

```text
read the key of the file, or create it if there is no file yet
```

Renvoie : str ("" if the key is missing)

#### `try_read_data`

```python
try_read_data()
```

```text
method used by read_data for read the file once
```

Renvoie : dict ({"elements": list(dict)}, None if they can not be read)

#### `lock_storage`

```python
lock_storage()
```

```text
wait the end of the change of another program, then forbid the others
```

Renvoie : file (None if another program is too long)

**Méthodes de ses mères réécrites par cette classe** : `is_ready`, `read_data`, `write_data`, `get_data_version`, `change_data`, `update`, `to_dict`, `from_dict`

## Exterior

Fichier : [`classes/homeAutomation/domiciles/places/exteriors/exterior.py`](../../../classes/homeAutomation/domiciles/places/exteriors/exterior.py) · Hérite de : `Place`

```text
class which describes a place outside of the domicile (garden, terrace, driveway...): it is a place without floor

    example:
        garden = Exterior(placeName="jardin", placeType=EXTERIOR_TYPE_GARDEN, placeLength=20, placeWidth=10, readOnly=False)
        domicile.add_place(garden)
        print(garden.placeSurface) -> 200.0

    example of mod, a garden which knows its plants:
        class PlantedGarden(Exterior):
            @property
            def plants(self):
                return self.extraData.get("plants", [])
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `exteriorId` | non | identifier of the exterior, same value as placeId (str) |

**Méthodes de ses mères réécrites par cette classe** : `to_dict`

## FolderElementStorage

Fichier : [`classes/storages/folderElementStorage.py`](../../../classes/storages/folderElementStorage.py) · Hérite de : `ElementStorage`

```text
class which keeps elements in a folder: one json file by element, easy to read and modify by the user:

    the uuid of an element is the name of its file, without ".json": a user can add, modify or remove an element with its files explorer

    nothing is encrypted: never use it for something secret (see EncryptedElementStorage)
    a damaged file is ignored and never erased: the user can repair it

    example:
        storage = FolderElementStorage(folderPath="/home/senna/.senna/graphicThemes", storageName="graphicThemes", readOnly=False)
        storage.save_element({"uuid": "my theme", "themeColors": {"accent": "#2fd6f7"}})     # writes "my theme.json"
        storage.read_elements()
```

**Paramètres de création ajoutés par cette classe**

- `folderPath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `folderPath` | oui | path of the folder of the elements, it is created at the first change (str) |

**Méthodes ajoutées par cette classe**

#### `get_element_path`

```python
get_element_path(elementUuid: str)
```

```text
get the path of the file of an element
```

Renvoie : str ("" if the uuid can not be the name of a file)

**Méthodes de ses mères réécrites par cette classe** : `is_ready`, `read_data`, `write_data`, `get_data_version`, `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceBooleanValue

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceBooleanValue.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceBooleanValue.py) · Hérite de : `HomeAutomationDeviceValue`

```text
class of a value of a device which is True or False: a light on or off, a child lock, an option...

    example, the switch of a lamp:
        switch = HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="switch", homeAutomationDeviceValueName="light", homeAutomationDeviceValueIsWritable=True, readOnly=False)

        switch.request_on()
        switch.is_on()              -> False, the lamp has not answered yet
        switch.confirm_value(True)
        switch.is_on()              -> True
```

**Méthodes ajoutées par cette classe**

#### `is_on`

```python
is_on()
```

```text
know if the last value given by the device is True
```

Renvoie : bool (False if the value is unknown)

#### `request_on`

```python
request_on()
```

```text
ask the value True
```

Renvoie : bool (False if the class is locked or if the value can not be changed)

#### `request_off`

```python
request_off()
```

```text
ask the value False
```

Renvoie : bool (False if the class is locked or if the value can not be changed)

#### `request_toggle`

```python
request_toggle()
```

```text
ask the opposite of the value: like the push button of a lamp
(if a value is already asked, its opposite is asked: two quick presses bring back the lamp to its first state)
```

Renvoie : bool (False if the class is locked, if the value can not be changed or if it is unknown)

## HomeAutomationDeviceChoiceValue

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceChoiceValue.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceChoiceValue.py) · Hérite de : `HomeAutomationDeviceValue`

```text
class of a value of a device which is chosen in a list: a mode of heating, a sound, an effect of light...
    (the user sees the name of the choice, the device receives its value)

    example, the mode of a heating:
        mode = HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="mode", homeAutomationDeviceValueChoices=[{"value": 0, "name": "off"}, {"value": 1, "name": "comfort"}, {"value": 11, "name": "economy"}], homeAutomationDeviceValueIsWritable=True, readOnly=False)

        mode.get_choices_names()            -> ["off", "comfort", "economy"]
        mode.request_choice("economy")      -> True, the value 11 is asked
        mode.request_choice("holiday")      -> False, there is no such choice
        mode.confirm_value(11)
        mode.get_confirmed_choice_name()    -> "economy"
```

**Méthodes ajoutées par cette classe**

#### `request_choice`

```python
request_choice(choiceName: str)
```

```text
ask a choice from its name
```

Renvoie : bool (False if the class is locked, if the value can not be changed or if there is no such choice)

#### `get_choices_names`

```python
get_choices_names()
```

```text
get the names of all the choices, for example for show them in a list
```

Renvoie : list(str) (\[\] if there are no choices)

#### `get_confirmed_choice_name`

```python
get_confirmed_choice_name()
```

```text
get the name of the last choice given by the device
```

Renvoie : str ("" if it is unknown or out of the choices)

#### `get_requested_choice_name`

```python
get_requested_choice_name()
```

```text
get the name of the choice asked
```

Renvoie : str ("" if nothing is asked)

## HomeAutomationDeviceColorValue

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceColorValue.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceColorValue.py) · Hérite de : `HomeAutomationDeviceValue`

```text
class of a value of a device which is a color, written like in a web page: "#ff8800"
    (two characters for the red, two for the green, two for the blue: from 00 to ff, capital letters or not)

    example, the color of a lamp:
        color = HomeAutomationDeviceColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueIsWritable=True, readOnly=False)

        color.request_color(255, 136, 0)    -> True, "#ff8800" is asked
        color.request_value("#00ff00")      -> True
        color.request_value("green")        -> False
        color.confirm_value("#00ff00")
        color.get_confirmed_color()         -> {"red": 0, "green": 255, "blue": 0}
```

**Méthodes ajoutées par cette classe**

#### `get_text_from_color` *(statique)*

```python
get_text_from_color(red: int, green: int, blue: int)
```

```text
get the text of a color from its red, its green and its blue (from 0 to 255)

    example:
        get_text_from_color(255, 136, 0) -> "#ff8800"
```

Renvoie : str ("" if a number is not conform)

#### `get_color_from_text` *(statique)*

```python
get_color_from_text(text: str)
```

```text
get the red, the green and the blue of a color from its text

    example:
        get_color_from_text("#ff8800") -> {"red": 255, "green": 136, "blue": 0}
```

Renvoie : dict ({} if the text is not conform)

#### `request_color`

```python
request_color(red: int, green: int, blue: int)
```

```text
ask a color from its red, its green and its blue (from 0 to 255)
```

Renvoie : bool (False if the class is locked, if the value can not be changed or if a number is not conform)

#### `get_confirmed_color`

```python
get_confirmed_color()
```

```text
get the red, the green and the blue of the last color given by the device
```

Renvoie : dict ({} if it is unknown)

#### `get_requested_color`

```python
get_requested_color()
```

```text
get the red, the green and the blue of the color asked
```

Renvoie : dict ({} if nothing is asked)

**Méthodes de ses mères réécrites par cette classe** : `compare_values`

## HomeAutomationDeviceNumberValue

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceNumberValue.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceNumberValue.py) · Hérite de : `HomeAutomationDeviceValue`

```text
class of a value of a device which is a number: a brightness, a temperature, a delay...

    example, the brightness of a lamp:
        brightness = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceValueName="brightness", homeAutomationDeviceNumberValueUnit="%", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False)

        brightness.request_value(50)        -> True
        brightness.request_value(150)       -> False, the lamp does not accept it
```

**Paramètres de création ajoutés par cette classe**

- `homeAutomationDeviceNumberValueUnit: str = ''`
- `homeAutomationDeviceNumberValueMinimum: float = None`
- `homeAutomationDeviceNumberValueMaximum: float = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `homeAutomationDeviceNumberValueUnit` | oui | unit shown to the user (%, °C, s...), "" if there is none (str) |
| `homeAutomationDeviceNumberValueMinimum` | oui | smallest number accepted by the device (int or float (None: no limit)) |
| `homeAutomationDeviceNumberValueMaximum` | oui | biggest number accepted by the device (int or float (None: no limit)) |

**Méthodes ajoutées par cette classe**

#### `set_limits`

```python
set_limits(minimum, maximum)
```

```text
change the minimum and the maximum together (None: no limit)
(one after the other, the new minimum could be refused because of the old maximum)
```

Renvoie : bool (False if the class is locked or if the limits are not conform)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceTextValue

Fichier : [`classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceTextValue.py`](../../../classes/homeAutomation/homeAutomationDevices/homeAutomationDeviceValues/homeAutomationDeviceTextValue.py) · Hérite de : `HomeAutomationDeviceValue`

```text
class of a value of a device which is a text: the message of a screen, the code of a door, a version...

    example, the code of a door:
        code = HomeAutomationDeviceTextValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceTextValueMinimumLength=4, homeAutomationDeviceTextValueMaximumLength=10, homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueIsSecret=True, readOnly=False)

        code.request_value("4821")      -> True
        code.request_value("12")        -> False, the text is too short
        str(code)                       -> the code is hidden
```

**Paramètres de création ajoutés par cette classe**

- `homeAutomationDeviceTextValueMinimumLength: int = 0`
- `homeAutomationDeviceTextValueMaximumLength: int = 1000`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `homeAutomationDeviceTextValueMinimumLength` | oui | minimum number of characters of the text (int) |
| `homeAutomationDeviceTextValueMaximumLength` | oui | maximum number of characters of the text (int (1000 at the most)) |

**Méthodes ajoutées par cette classe**

#### `set_limits`

```python
set_limits(minimum, maximum)
```

```text
change the minimum and the maximum number of characters together
(one after the other, the new minimum could be refused because of the old maximum)
```

Renvoie : bool (False if the class is locked or if the limits are not conform)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## HomeAutomationDeviceTool

Fichier : [`classes/tools/homeAutomationTools/homeAutomationDeviceTool.py`](../../../classes/tools/homeAutomationTools/homeAutomationDeviceTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a home automation device tool

    (it answers to simple questions about the devices: it keeps nothing, and it does not know the devices of the domicile, see HomeAutomationDeviceManager)
    (it is also useful to the programs which receive devices from another computer)

    example:
        record = HomeAutomationDeviceTool.get_device_record(lamp)       # dict to save, or to send
        lamp = HomeAutomationDeviceTool.build_device(record)            # the same lamp, in its own class

        HomeAutomationDeviceTool.find_devices(devices, {"homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING, "homeAutomationDevicePlaceId": kitchen.placeId})
```

**Méthodes ajoutées par cette classe**

#### `have_same_address` *(statique)*

```python
have_same_address(firstDevice: HomeAutomationDevice, secondDevice: HomeAutomationDevice)
```

```text
know if two devices are the same real device: same program, same protocol and same address
(two programs can both use the address 17 of their own computer)
```

Renvoie : bool (False if an address is unknown)

#### `get_device_class` *(statique)*

```python
get_device_class(deviceClassName: str)
```

```text
get a class of device from its name: HomeAutomationDevice, or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_device_classes_names` *(statique)*

```python
get_device_classes_names(device: HomeAutomationDevice)
```

```text
get the name of the class of a device, then the names of its mothers until HomeAutomationDevice
(they are saved with the device: if the class of a mod is not found, the device is loaded with the first known mother)
```

Renvoie : list(str) (\[\] if it is not a device)

#### `get_device_record` *(statique)*

```python
get_device_record(device: HomeAutomationDevice, lastRecord: dict = None, keepRequests: bool = False)
```

```text
get the dict to save for a device: its data and the names of its classes
    - lastRecord: record from which the device was built. If its class was unknown (mod disabled), its name and its own informations are kept
    - the contents asked are not in the record: an old order must not open a door after a restart (keepRequests: only used for a copy of the device)
    - the address and the secret contents are in the record: it must be saved in an encrypted file
```

Renvoie : dict ({} if the device is not conform)

#### `build_device` *(statique)*

```python
build_device(record: dict)
```

```text
build again a device from its record, with the first of its classes which is known
    - the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the device from being loaded
    - the device is not reachable: it did not answer since the record
```

Renvoie : HomeAutomationDevice (None if the record is damaged)

#### `get_device_parts` *(statique)*

```python
get_device_parts(device: HomeAutomationDevice)
```

```text
get the parts of a device
```

Renvoie : list(HomeAutomationDevice) (\[\] if it is not a MultiDevice)

#### `get_silence_limit` *(statique)*

```python
get_silence_limit(device: HomeAutomationDevice, silenceLimit: float = 0, answerLimit: float = 0)
```

```text
get the duration without sign which is normal for a device
(silenceLimit: duration of a device which does not sleep, answerLimit: duration given to a device for answer. A part has no limit of its own: give its MultiDevice)
```

Renvoie : float (in seconds, math.inf: no limit)

#### `find_devices` *(statique)*

```python
find_devices(devices: list, filters: dict)
```

```text
get the devices which have the awaited values
(filters: {name of the attribute: awaited value}, the attributes of the daughters and of the mods can be used too)

    example:
        find_devices(devices, {"homeAutomationDeviceRole": "lighting", "homeAutomationDeviceIsReachable": True})
```

Renvoie : list(HomeAutomationDevice) (\[\] if there is none, or if the filters are not conform)

#### `is_device_in_target` *(statique)*

```python
is_device_in_target(device: HomeAutomationDevice, targetType: str, targetId: str, role: str = '')
```

```text
method used by the scenarios for know if a device is in a target
    - targetType: device, place or domicile, see SCENARIO_TARGETS
    - targetId: uuid of the device, id of the place or id of the domicile, "" with domicile for all the devices
    - role: role of the devices, "" for all the roles, ignored if the target is a device
```

Renvoie : bool

#### `sort_devices` *(statique)*

```python
sort_devices(devices: list)
```

```text
sort devices in the order of the alphabet, for show them
(two devices can have the same name: their uuid is then used, the order never changes)
```

Renvoie : list(HomeAutomationDevice) (the values which are not a device are not kept)

## HomeAutomationManager

Fichier : [`classes/homeAutomation/homeAutomationManagers/homeAutomationManager.py`](../../../classes/homeAutomation/homeAutomationManagers/homeAutomationManager.py) · Hérite de : `ElementManager`

```text
class contained all basic information/functionality of the managers of the home (domiciles, devices...)

    a manager keeps its elements in an ElementStorage, given to open: another storage (database...) does not change the managers
    each change gives an event, written in the log of the manager and given to on_event

    example:
        class MyManager(DomicileManager):
            def on_event(self, event):
                print(event.event)
```

**Méthodes de ses mères réécrites par cette classe** : `get_event_classes`

## MultiDevice

Fichier : [`classes/homeAutomation/homeAutomationDevices/multiDevices/multiDevice.py`](../../../classes/homeAutomation/homeAutomationDevices/multiDevices/multiDevice.py) · Hérite de : `HomeAutomationDevice`

```text
class which describes a device which does several things: each thing is a part, and each part is a normal device (relay, light, sensor...)
    (a double relay has two parts Relay, a plug which measures its consumption has a Switch and a MeasureSensor)
    (each part has its own name, its own role and its own place: a double relay can control two rooms)
    (there is only one real device: the parts follow its protocol, its program, its domicile and its reachability, see align_parts)
    (the address of a part is only its number inside the device, for example the endpoint of a Z-Wave device)

    example:
        kitchenRelay = Relay(homeAutomationDeviceName="light of the kitchen", homeAutomationDeviceAddress="1", readOnly=False)
        hallRelay = Relay(homeAutomationDeviceName="light of the hall", homeAutomationDeviceAddress="2", readOnly=False)
        doubleRelay = MultiDevice(multiDeviceParts=[kitchenRelay, hallRelay], homeAutomationDeviceName="double relay", readOnly=False)

        doubleRelay.get_part(hallRelay.uuid).turn_on()
        doubleRelay.get_parts_by_class(Relay)   -> [kitchenRelay, hallRelay]
```

**Paramètres de création ajoutés par cette classe**

- `multiDeviceParts: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `multiDeviceParts` | oui | parts of the device, each one is a normal device: relay, light, sensor... (saved with the names of their classes) (list) |

**Méthodes ajoutées par cette classe**

#### `get_part_classes` *(statique)*

```python
get_part_classes()
```

```text
get the classes accepted for the parts, written again by the daughters
```

Renvoie : tuple (of classes)

#### `align_parts`

```python
align_parts()
```

```text
give to the parts the informations of the whole device: there is only one real device
(called by the methods of the class. Call it after a direct change of one of these attributes: protocol, program, domicile, reachability)
```

Renvoie : None

#### `have_part`

```python
have_part(partUuid: str)
```

```text
check if the device has a part
```

Renvoie : bool

#### `get_part`

```python
get_part(partUuid: str)
```

```text
get a part from its uuid
```

Renvoie : HomeAutomationDevice (None if the part is unknown)

#### `get_parts_by_class`

```python
get_parts_by_class(partClass: type)
```

```text
get the parts of a class, the ones of its daughters too

    example, all the lights of the device:
        device.get_parts_by_class(LightController)
```

Renvoie : list(HomeAutomationDevice) (\[\] if there is none)

#### `add_part`

```python
add_part(part: HomeAutomationDevice)
```

```text
add a part to the device
```

Renvoie : bool (False if the class is locked, or if the part is not accepted or already there)

#### `remove_part`

```python
remove_part(partUuid: str)
```

```text
remove a part of the device
```

Renvoie : bool (False if the class is locked or if the part is unknown)

#### `restore_parts`

```python
restore_parts(partsData: list)
```

```text
build again the parts from their records (given by to_dict), an exception is raised if a record is bad
(the class of a mod which is disabled is replaced by its mother, its informations are kept)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `get_restored_attributes_names`, `get_control_right`, `set_reachable`, `set_unreachable`, `restore_informations`, `update`, `to_dict`

## PlaceScenarioCondition

Fichier : [`classes/homeAutomation/scenarios/scenarioConditions/placeScenarioCondition.py`](../../../classes/homeAutomation/scenarios/scenarioConditions/placeScenarioCondition.py) · Hérite de : `ScenarioCondition`

```text
class which describes a condition of a scenario on a place: only if the living room is colder than 19, only if its window is closed...

    the value is the one of the place, calculated now from all its sensors (see PlaceTool)
    an unknown value (no sensor, or no sensor which answers) refuses the launch

    example, only if the window of the living room is closed:
        condition = PlaceScenarioCondition(placeScenarioConditionPlaceId=livingRoom.placeId, placeScenarioConditionValueType=BINARY_SENSOR_WINDOW, placeScenarioConditionComparison="equal", placeScenarioConditionValueContent=False, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `placeScenarioConditionPlaceId: str = ''`
- `placeScenarioConditionValueType: str = 'temperature'`
- `placeScenarioConditionComparison: str = 'lower'`
- `placeScenarioConditionValueContent=0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `placeScenarioConditionPlaceId` | oui | id of the room or of the exterior, "" if it is not chosen (str) |
| `placeScenarioConditionValueType` | oui | what is watched: a type of measure or of detection, see MEASURE\_SENSOR\_TYPES and BINARY\_SENSOR\_TYPES (str, example: "temperature", "humidity", "motion") |
| `placeScenarioConditionComparison` | oui | comparison between the value of the place and the awaited one (str: equal, different, lower, higher) |
| `placeScenarioConditionValueContent` | oui | awaited value (int or float for a measure, bool for a detection) |

**Méthodes de ses mères réécrites par cette classe** : `is_fulfilled`, `update`, `to_dict`, `from_dict`

## PlaceScenarioTrigger

Fichier : [`classes/homeAutomation/scenarios/scenarioTriggers/placeScenarioTrigger.py`](../../../classes/homeAutomation/scenarios/scenarioTriggers/placeScenarioTrigger.py) · Hérite de : `ScenarioTrigger`

```text
class which describes a trigger of a scenario: the temperature, the humidity... or a detection of a place changes

    the value is the one of the place, calculated from all its sensors (see PlaceTool): a sensor can be replaced without changing the scenario
    the events of a PlaceMonitor must be given to the ScenarioManager, see treat_event

    the scenario is launched when the value BECOMES the awaited one: a temperature which goes from 18.5 to 18 does not launch again "lower than 19"
    the first value of a place which was unknown launches the scenario too, if it is the awaited one
    (start the PlaceMonitor before the sensors answer: the values already known at its first check are not signaled)

    two scenarios are needed for a heating, with a gap between them: turn on under 19, turn off over 20

    example, too cold in the living room:
        trigger = PlaceScenarioTrigger(placeScenarioTriggerPlaceId=livingRoom.placeId, placeScenarioTriggerValueType=MEASURE_SENSOR_TEMPERATURE, placeScenarioTriggerComparison="lower", placeScenarioTriggerValueContent=19, readOnly=False)

    example, a window is opened:
        trigger = PlaceScenarioTrigger(placeScenarioTriggerPlaceId=livingRoom.placeId, placeScenarioTriggerValueType=BINARY_SENSOR_WINDOW, placeScenarioTriggerComparison="equal", placeScenarioTriggerValueContent=True, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `placeScenarioTriggerPlaceId: str = ''`
- `placeScenarioTriggerValueType: str = 'temperature'`
- `placeScenarioTriggerComparison: str = 'lower'`
- `placeScenarioTriggerValueContent=0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `placeScenarioTriggerPlaceId` | oui | id of the room or of the exterior, "" if it is not chosen (str) |
| `placeScenarioTriggerValueType` | oui | what is watched: a type of measure or of detection, see MEASURE\_SENSOR\_TYPES and BINARY\_SENSOR\_TYPES (str, example: "temperature", "humidity", "motion") |
| `placeScenarioTriggerComparison` | oui | comparison between the value of the place and the awaited one (str: any, equal, different, lower, higher) |
| `placeScenarioTriggerValueContent` | oui | awaited value, ignored with any (int or float for a measure, bool for a detection) |

**Méthodes ajoutées par cette classe**

#### `get_event_contents`

```python
get_event_contents(event)
```

```text
method used by is_triggered for get the old and the new values written in the event of a place: the events only contain texts

    example:
        PlaceMeasureChanged, "19.5" and "18.9"      -> (19.5, 18.9)
        PlaceDetectionStarted, "" and "True"        -> (None, True)
```

Renvoie : tuple (old value, new value) (None: unknown, or text which is not conform)

**Méthodes de ses mères réécrites par cette classe** : `is_triggered`, `update`, `to_dict`, `from_dict`

## PlaceTool

Fichier : [`classes/tools/homeAutomationTools/placeTool.py`](../../../classes/tools/homeAutomationTools/placeTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a place tool

    it calculates what the sensors of a place (room or exterior) say: temperature, humidity, motion, open window...
        - nothing is written in the place: the answer is always the one of its sensors, now
        - several sensors: the average for a measure (the sum for power and energy), and only one sensor which detects is enough for a detection
        - a sensor which does not answer anymore is ignored. If no sensor answers, the result is None: unknown, never an old value

    a mod adds its own measure only by giving a new type to a sensor: MeasureSensor(measureSensorType="noise")

    example:
        devices = deviceManager.get_devices()

        PlaceTool.get_place_measure(kitchen.placeId, devices, MEASURE_SENSOR_TEMPERATURE)       # 21.5
        PlaceTool.get_place_detection(kitchen.placeId, devices, BINARY_SENSOR_WINDOW)           # True: a window is open
        PlaceTool.get_place_measures(kitchen.placeId, devices)
            # {"temperature": {"value": 21.5, "unit": "°C", "sensorsCount": 2, "answeringSensorsCount": 2}}
```

**Méthodes ajoutées par cette classe**

#### `is_device_answering` *(statique)*

```python
is_device_answering(device: HomeAutomationDevice, silenceLimit: float = 0)
```

```text
know if the values of a device can be trusted now
(silenceLimit: duration in seconds without sign, longer for a device which sleeps, see HomeAutomationDeviceTool.get_silence_limit)
```

Renvoie : bool (False if it is disabled, unreachable, or silent for too long)

#### `is_measuring_device` *(statique)*

```python
is_measuring_device(device: HomeAutomationDevice)
```

```text
know if a device gives informations about its place: a sensor, but also a plug which measures its consumption, a thermostat...
```

Renvoie : bool

#### `get_place_sensors` *(statique)*

```python
get_place_sensors(placeId: str, devices: list, silenceLimit: float = 0)
```

```text
get the sensors of a place, the parts of the MultiDevice included, and the other devices which measure something, see is_measuring_device
(devices: whole devices, given by HomeAutomationDeviceManager.get_devices. A part without place is in the place of its device)
```

Renvoie : list(dict) (\[{"sensor": Sensor, "isAnswering": bool}\])

#### `get_sensor_measures` *(statique)*

```python
get_sensor_measures(sensor: Sensor)
```

```text
get what a sensor measures: its main measure, and its other values whose key is a type of measure ("humidity"...)
(the settings of the sensor and its secret values are not measures of the place)
```

Renvoie : list(dict) (\[{"type": str, "value": int or float (None: unknown), "unit": str}\])

#### `get_sensor_detections` *(statique)*

```python
get_sensor_detections(sensor: Sensor)
```

```text
get what a sensor detects: its main detection, and its other values whose key is a type of detection ("motion"...)
```

Renvoie : list(dict) (\[{"type": str, "isDetected": bool (None: unknown)}\])

#### `convert_measure` *(statique)*

```python
convert_measure(value, unit: str)
```

```text
convert a measure in the unit used by the core, see MEASURE_UNIT_CONVERSIONS in globalValues

    example:
        68, "°F" -> {"value": 20.0, "unit": "°C"}
```

Renvoie : dict ({"value": int or float, "unit": str}, the same ones if the unit is not in the list)

#### `calculate_measure` *(statique)*

```python
calculate_measure(measureType: str, measures: list)
```

```text
calculate only one measure from the ones of several sensors: the average, or the sum (see MEASURE_SENSOR_SUMMED_TYPES in globalValues)
(measures: list of {"value", "unit"}. Two different units can not be mixed: the usual one is kept, or the one of the first sensor)
```

Renvoie : dict ({"value": int or float (None: unknown), "unit": str})

#### `get_place_measures` *(statique)*

```python
get_place_measures(placeId: str, devices: list, silenceLimit: float = 0)
```

```text
get all the measures of a place
(a measure whose sensors do not answer stays in the result, with None: the user sees that it is unknown)
```

Renvoie : dict ({type: {"value": int or float (None: unknown), "unit": str, "sensorsCount": int, "answeringSensorsCount": int}})

#### `get_place_measure` *(statique)*

```python
get_place_measure(placeId: str, devices: list, measureType: str, silenceLimit: float = 0)
```

```text
get one measure of a place
```

Renvoie : int or float (None if it is unknown: no sensor of this type, or no sensor which answers)

#### `get_place_detections` *(statique)*

```python
get_place_detections(placeId: str, devices: list, silenceLimit: float = 0)
```

```text
get all the detections of a place: only one sensor which detects is enough
```

Renvoie : dict ({type: {"isDetected": bool (None: unknown), "sensorsCount": int, "answeringSensorsCount": int}})

#### `get_place_detection` *(statique)*

```python
get_place_detection(placeId: str, devices: list, detectionType: str, silenceLimit: float = 0)
```

```text
know if something is detected in a place: motion, open window, leak...
```

Renvoie : bool (None if it is unknown: no sensor of this type, or no sensor which answers)

#### `get_place_thermostats` *(statique)*

```python
get_place_thermostats(placeId: str, devices: list)
```

```text
get the thermostats of a place, the parts of the MultiDevice included
(devices: whole devices, given by HomeAutomationDeviceManager.get_devices. A part without place is in the place of its device)
```

Renvoie : list(ThermostatController)

#### `convert_wanted_temperature` *(statique)*

```python
convert_wanted_temperature(temperature: float, unit: str)
```

```text
convert a temperature in °C in the unit of a thermostat, it is the opposite of convert_measure

    example:
        20, "°F" -> 68.0
```

Renvoie : int or float (the same one if the unit is not in MEASURE\_UNIT\_CONVERSIONS)

#### `get_place_wanted_temperature` *(statique)*

```python
get_place_wanted_temperature(placeId: str, devices: list, silenceLimit: float = 0)
```

```text
get the temperature wanted in a place, in °C: the one confirmed by its thermostats, the average if they are different
(it is never kept in the place, like its measures)
```

Renvoie : int or float (None if it is unknown: no thermostat, or no thermostat which answers)

## Room

Fichier : [`classes/homeAutomation/domiciles/places/rooms/room.py`](../../../classes/homeAutomation/domiciles/places/rooms/room.py) · Hérite de : `Place`

```text
class which describes a room of the domicile (kitchen, bedroom, garage...): it is a place with a floor

    example:
        kitchen = Room(placeName="cuisine", placeType=ROOM_TYPE_KITCHEN, roomFloor=0, placeLength=4, placeWidth=3.5, readOnly=False)
        domicile.add_place(kitchen)
        print(kitchen.placeSurface) -> 14.0

    example of mod, a room which knows the color of its walls:
        class PaintedRoom(Room):
            @property
            def color(self):
                return self.extraData.get("color", "")

        bedroom = PaintedRoom(placeName="chambre", extraData={"color": "blue"})
```

**Paramètres de création ajoutés par cette classe**

- `roomFloor: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `roomId` | non | identifier of the room, same value as placeId (str) |
| `roomFloor` | oui | floor of the room (int (0: ground floor, -1: basement, 1: first floor...)) |

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## Sensor

Fichier : [`classes/homeAutomation/homeAutomationDevices/sensors/sensor.py`](../../../classes/homeAutomation/homeAutomationDevices/sensors/sensor.py) · Hérite de : `HomeAutomationDevice`

```text
class mother of all the devices which inform: motion, open door, temperature...
    (nothing is asked to a sensor: its values are only read)
```

**Méthodes ajoutées par cette classe**

#### `is_recent`

```python
is_recent(duration: float)
```

```text
know if the sensor gave a sign since a duration, in seconds: an old measure can be false
```

Renvoie : bool (False if the sensor was never seen)

## ZwaveDevice

Fichier : [`classes/homeAutomation/protocolDevices/zwaveDevice.py`](../../../classes/homeAutomation/protocolDevices/zwaveDevice.py) · Hérite de : `ProtocolDevice`

```text
class which describes what the Z-Wave protocol must know about a device
    (the address of the device is its number in the Z-Wave network, its node id. For a MultiDevice, the address of each part is the number of its endpoint)

    example:
        remote = RemoteController(buttonsCount=4, homeAutomationDeviceAddress="12", homeAutomationDeviceProtocolDevice=ZwaveDevice(protocolDeviceIsListening=False), readOnly=False)
        remote.homeAutomationDeviceProtocolName                                 -> "zwave"
        remote.homeAutomationDeviceProtocolDevice.only_wakes_up_when_used()     -> True
```

**Paramètres de création ajoutés par cette classe**

- `zwaveManufacturerId: int = 0`
- `zwaveProductType: int = 0`
- `zwaveProductId: int = 0`
- `zwaveEndpointsCount: int = 0`
- `zwaveSecurityClass: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `zwaveManufacturerId` | oui | number of the manufacturer, 0 if it is unknown (int) |
| `zwaveProductType` | oui | number of the type of product chosen by the manufacturer, 0 if it is unknown (int) |
| `zwaveProductId` | oui | number of the product chosen by the manufacturer, the three numbers find the real model in a database, 0 if it is unknown (int) |
| `zwaveEndpointsCount` | oui | number of endpoints of the device: the things that it can do separately, 0 for a simple device (int) |
| `zwaveSecurityClass` | oui | security of the messages, see ZWAVE\_SECURITY\_CLASSES in globalValues, "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `get_node_id` *(statique)*

```python
get_node_id(address: str)
```

```text
get the number of a device in the Z-Wave network from its address
```

Renvoie : int (None if it is not a Z-Wave address)

#### `is_long_range_address` *(statique)*

```python
is_long_range_address(address: str)
```

```text
know if an address is the one of a Z-Wave Long Range device: it speaks directly to the stick, without the help of the other devices
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `is_secure`, `update`, `to_dict`, `from_dict`

## BinarySensor

Fichier : [`classes/homeAutomation/homeAutomationDevices/sensors/binarySensor.py`](../../../classes/homeAutomation/homeAutomationDevices/sensors/binarySensor.py) · Hérite de : `Sensor`

```text
class which describes a sensor which only answers yes or no: motion, open door, leak, smoke...

    example:
        sensor = BinarySensor(binarySensorType=BINARY_SENSOR_DOOR, homeAutomationDeviceName="entrance", readOnly=False)
        sensor.confirm_value("detected", True)  -> the door is open
        sensor.is_detected()                    -> True
```

**Paramètres de création ajoutés par cette classe**

- `binarySensorType: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `binarySensorType` | oui | what the sensor detects, see BINARY\_SENSOR\_TYPES in globalValues (any other text is accepted), "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `is_detected`

```python
is_detected()
```

```text
know if the sensor detects something: motion, open door, leak...
```

Renvoie : bool (False if the state is unknown)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_state_events`, `get_attributes_values`, `update`, `to_dict`, `from_dict`

## ButtonController

Fichier : [`classes/homeAutomation/homeAutomationDevices/sensors/buttonControllers/buttonController.py`](../../../classes/homeAutomation/homeAutomationDevices/sensors/buttonControllers/buttonController.py) · Hérite de : `Sensor`

```text
class which describes a button which gives orders to the house, it controls nothing by itself: wall button, doorbell...
    (a gesture is an action and not a state: two identical presses give two events HomeAutomationDeviceButtonPressed)

    example:
        button = ButtonController(homeAutomationDeviceName="bedside button", readOnly=False)
        button.confirm_value("button1", BUTTON_LONG_PRESS)
        button.get_last_gesture()               -> "longPress"
```

**Méthodes ajoutées par cette classe**

#### `get_button_key` *(statique)*

```python
get_button_key(buttonNumber: int)
```

```text
get the key of the value of a button
```

Renvoie : str (example: "button1", the first button is the number 1)

#### `create_button_value` *(statique)*

```python
create_button_value(buttonNumber: int)
```

```text
create the value of a button, it contains its last gesture
```

Renvoie : HomeAutomationDeviceChoiceValue

#### `get_buttons_keys`

```python
get_buttons_keys()
```

```text
get the keys of the values of the buttons
```

Renvoie : list(str) (example: \["button1", "button2"\])

#### `get_last_gesture`

```python
get_last_gesture(buttonNumber: int = 1)
```

```text
get the last gesture on a button
```

Renvoie : str (see BUTTON\_GESTURES in globalValues, None if the button is unknown or was never pressed)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `is_momentary_value`, `get_state_events`

## CoverController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/coverControllers/coverController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/coverControllers/coverController.py) · Hérite de : `ControllableDevice`

```text
class which describes a cover: shutter, blind, curtain, awning, garage door, gate...
    (position: 0 % is closed, 100 % is open, the protocol converts it)
    (a cover which does not know its position: remove its value with remove_value(HOME_AUTOMATION_VALUE_POSITION), it is then opened and closed by its movement)
    (a garage door and a gate do not have the role of a shutter: an order given to all the shutters never opens them)

    example:
        shutter = CoverController(homeAutomationDeviceName="bedroom shutter", coverType=COVER_SHUTTER, readOnly=False)
        shutter.open_cover()                    -> asked by the user
        shutter.stop_cover()                    -> the order to open is forgotten
        shutter.set_position(50)                -> half open
```

**Paramètres de création ajoutés par cette classe**

- `coverType: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `coverType` | oui | kind of cover, see COVER\_TYPES in globalValues (any other text is accepted), "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `get_usual_role` *(statique)*

```python
get_usual_role(coverType: str)
```

```text
get the role of a kind of cover: a garage door and a gate are not shutters
```

Renvoie : str (see HOME\_AUTOMATION\_ROLES in globalValues)

#### `has_position`

```python
has_position()
```

```text
know if the cover knows its position
```

Renvoie : bool

#### `get_position`

```python
get_position()
```

```text
get the last position given by the cover, in % (0: closed, 100: open)
```

Renvoie : int or float (None if it is unknown)

#### `is_open`

```python
is_open()
```

```text
know if the cover is open, even a little
```

Renvoie : bool (False if the position is unknown)

#### `is_closed`

```python
is_closed()
```

```text
know if the cover is completely closed
```

Renvoie : bool (False if the position is unknown)

#### `is_moving`

```python
is_moving()
```

```text
know if the cover is opening or closing now
```

Renvoie : bool (False if it is unknown)

#### `open_cover`

```python
open_cover()
```

```text
ask to the cover to open completely
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

#### `close_cover`

```python
close_cover()
```

```text
ask to the cover to close completely
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

#### `stop_cover`

```python
stop_cover()
```

```text
ask to the cover to stop where it is
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

#### `set_position`

```python
set_position(position: float)
```

```text
ask a position to the cover, in % (0: closed, 100: open)
```

Renvoie : bool (False if the cover is locked, if it does not know its position or if the number is not conform)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_control_right`, `get_state_events`, `request_value`, `get_attributes_values`, `update`, `to_dict`, `from_dict`

## DeviceScenarioTool

Fichier : [`classes/tools/homeAutomationTools/deviceScenarioTool.py`](../../../classes/tools/homeAutomationTools/deviceScenarioTool.py) · Hérite de : `ScenarioTool`

```text
class contained all basic information/functionality of a device scenario tool

    (it creates the usual actions, triggers and conditions about the devices of the home, and it has all the methods of ScenarioTool)
    (a program which uses the devices must import it, or one of its actions: a saved action is only found again if its class is imported)

    example, the scenario "good night":
        scenario = Scenario(scenarioName="good night", readOnly=False)
        scenario.add_action(DeviceScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId))
        scenario.add_action(DeviceScenarioTool.create_wait_action(120))
        scenario.add_action(DeviceScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))
```

**Méthodes ajoutées par cette classe**

#### `create_device_action` *(statique)*

```python
create_device_action(key: str, content, targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which gives an order to a device, to a place or to the domicile

    example:
        DeviceScenarioTool.create_device_action("open", True, SCENARIO_TARGET_DEVICE, gate.uuid)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_turn_on_action` *(statique)*

```python
create_turn_on_action(targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which turns on a device, or by default the lights of a place or of the domicile

    example:
        DeviceScenarioTool.create_turn_on_action(SCENARIO_TARGET_PLACE, kitchen.placeId)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_turn_off_action` *(statique)*

```python
create_turn_off_action(targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which turns off a device, or by default the lights of a place or of the domicile

    example:
        DeviceScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_brightness_action` *(statique)*

```python
create_brightness_action(brightness: float, targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which changes the brightness of the lights, in % (0 to 100)

    example:
        DeviceScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_color_action` *(statique)*

```python
create_color_action(color: str, targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which changes the color of the lights

    example:
        DeviceScenarioTool.create_color_action("#ff8800", SCENARIO_TARGET_DEVICE, ledStrip.uuid)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_device_trigger` *(statique)*

```python
create_device_trigger(key: str, content, targetType: str, targetId: str = '', role: str = '', comparison: str = 'equal', triggerName: str = '')
```

```text
create a trigger on the content of a device, of the devices of a place or of the domicile

    example, too hot in the living room:
        create_device_trigger("measure", 25, "device", thermometer.uuid, comparison="higher")
```

Renvoie : DeviceScenarioTrigger (None if a value is not conform)

#### `create_motion_trigger` *(statique)*

```python
create_motion_trigger(targetType: str, targetId: str = '', role: str = '', triggerName: str = '')
```

```text
create a trigger on the start of a detection: motion, door opened... (role: for choose the kind of sensor)
```

Renvoie : DeviceScenarioTrigger (None if a value is not conform)

#### `create_button_trigger` *(statique)*

```python
create_button_trigger(deviceUuid: str, buttonKey: str, gesture: str, triggerName: str = '')
```

```text
create a trigger on a button of a remote control (gesture: see BUTTON_GESTURES)

    example:
        create_button_trigger(remote.uuid, "button1", BUTTON_SHORT_PRESS)
```

Renvoie : DeviceScenarioTrigger (None if a value is not conform)

#### `create_place_trigger` *(statique)*

```python
create_place_trigger(placeId: str, valueType: str, comparison: str, content, triggerName: str = '')
```

```text
create a trigger on the temperature, the humidity... or on a detection of a place

    example, too cold in the living room:
        create_place_trigger(livingRoom.placeId, MEASURE_SENSOR_TEMPERATURE, "lower", 19)
```

Renvoie : PlaceScenarioTrigger (None if a value is not conform)

#### `create_device_condition` *(statique)*

```python
create_device_condition(key: str, content, targetType: str, targetId: str = '', role: str = '', comparison: str = 'equal', conditionName: str = '')
```

```text
create a condition on the content of a device, of the devices of a place or of the domicile
```

Renvoie : DeviceScenarioCondition (None if a value is not conform)

#### `create_place_condition` *(statique)*

```python
create_place_condition(placeId: str, valueType: str, comparison: str, content, conditionName: str = '')
```

```text
create a condition on the temperature, the humidity... or on a detection of a place

    example, only if the window is closed:
        create_place_condition(livingRoom.placeId, BINARY_SENSOR_WINDOW, "equal", False)
```

Renvoie : PlaceScenarioCondition (None if a value is not conform)

## DomicileManager

Fichier : [`classes/homeAutomation/homeAutomationManagers/domicileManager.py`](../../../classes/homeAutomation/homeAutomationManagers/domicileManager.py) · Hérite de : `HomeAutomationManager`

```text
class which manages the domiciles and their places: creation, changes, save, events

    it works on the computer which keeps the domiciles (homeAutomationSystem), which sends them to the other programs
    the domiciles are written by an ElementStorage, given to open: another storage (database...) does not change this class
    the devices are not kept here: a device only knows its domicileId and its placeId, see get_place

    example:
        manager = DomicileManager.create_computer_manager(EncryptedElementStorage.get_storage_path(DOMICILES_FOLDER_NAME, ""))
        domicile = manager.create_domicile("Maison", "occupied")
        manager.add_place(domicile.domicileId, Room(placeName="Salon", placeType="livingRoom"))
        manager.set_domicile_status(domicile.domicileId, "holiday")   # event: DomicileStatusChanged
```

**Méthodes ajoutées par cette classe**

#### `create_computer_manager` *(statique)*

```python
create_computer_manager(domicilesDirectory: str)
```

```text
method used by the programs for manage the domiciles kept in a folder of this computer
(if the domiciles can not be read, nothing is changed: see is_available)
```

Renvoie : DomicileManager

#### `read_domiciles`

```python
read_domiciles()
```

```text
read the domiciles and the uuid of the ones which are damaged
```

Renvoie : dict ({"domiciles": list(Domicile), "damagedUuids": list(str)}, None if they can not be read)

#### `get_domiciles`

```python
get_domiciles()
```

```text
get the domiciles, in the order of their creation
(they are copies: use the methods of the manager, or update_domicile, for save a change)
```

Renvoie : list(Domicile) (None if they can not be read)

#### `get_domicile`

```python
get_domicile(domicileId: str)
```

```text
get a domicile from its domicileId
```

Renvoie : Domicile (a copy, None if it does not exist)

#### `get_domiciles_by_name`

```python
get_domiciles_by_name(domicileName: str)
```

```text
get the domiciles which have a name, capital letters or not
```

Renvoie : list(Domicile) (\[\] if there is none)

#### `create_domicile`

```python
create_domicile(domicileName: str, domicileStatus: str = '', domicileFloorsCount: int = 0)
```

```text
create and save a domicile without place
```

Renvoie : Domicile (a copy, None if a value is not conform or if it is not saved)

#### `add_domicile`

```python
add_domicile(domicile: Domicile)
```

```text
save a new domicile, with its places
```

Renvoie : bool (False if it is not conform, already saved, or if one of its places is in another domicile)

#### `remove_domicile`

```python
remove_domicile(domicileId: str)
```

```text
remove a domicile and its places
(its devices are not changed: their manager must give them another domicile)
```

Renvoie : bool (False if it does not exist)

#### `update_domicile`

```python
update_domicile(domicile: Domicile)
```

```text
save a copy of a domicile given by the manager, after its modification
(each difference with the saved domicile gives its event. A change made by another program since the reading is lost: for only one value, prefer the other methods)
```

Renvoie : bool (False if it does not exist or if it is not conform)

#### `change_domicile`

```python
change_domicile(domicileId: str, method, failedOperation: str = 'failedUpdate', attributeName: str = '', newValue=None, place: Place = None)
```

```text
read a domicile, change it, save it and signal what changed, without another change at the same time, even by another program
(method: it receives the domicile and changes it, then returns True, or the domicile which replaces it, or False for refuse the change)
(failedOperation: key of get_event_classes, attributeName, newValue and place: given to the event of the failure)

    example:
        manager.change_domicile(domicileId, lambda domicile: domicile.update({"tags": ["family"]}))
```

Renvoie : bool (True also if there is nothing to change)

#### `rename_domicile`

```python
rename_domicile(domicileId: str, domicileName: str)
```

```text
change the name of a domicile
```

Renvoie : bool (False if the domicile does not exist, or if a value is not conform)

#### `set_domicile_status`

```python
set_domicile_status(domicileId: str, domicileStatus: str)
```

```text
change the status of a domicile (see DOMICILE_STATUSES, an other text is accepted)
```

Renvoie : bool (False if the domicile does not exist, or if a value is not conform)

#### `set_domicile_floors_count`

```python
set_domicile_floors_count(domicileId: str, domicileFloorsCount: int)
```

```text
change the number of floors of a domicile, above the ground floor
```

Renvoie : bool (False if the domicile does not exist, or if a value is not conform)

#### `set_domicile_dimensions`

```python
set_domicile_dimensions(domicileId: str, domicileLength: float = None, domicileWidth: float = None, domicileHeight: float = None)
```

```text
change the three dimensions of a domicile, in meters (None: not known)
```

Renvoie : bool (False if the domicile does not exist, or if a value is not conform)

#### `set_domicile_files`

```python
set_domicile_files(domicileId: str, domicilePlanFile: str = '', domicileModelFile: str = '')
```

```text
change the files which show a domicile in 2D and in 3D ("": no file)
```

Renvoie : bool (False if the domicile does not exist, or if a value is not conform)

#### `get_place`

```python
get_place(placeId: str)
```

```text
get a place from its placeId, whatever its domicile

    example, place of a device:
        manager.get_place(device.homeAutomationDevicePlaceId)
```

Renvoie : Place (a copy, None if it does not exist)

#### `get_place_domicile`

```python
get_place_domicile(placeId: str)
```

```text
get the domicile which has a place
```

Renvoie : Domicile (a copy, None if no domicile has this place)

#### `find_used_place`

```python
find_used_place(domicile: Domicile, otherDomiciles: list)
```

```text
find a place of a domicile which is already in another one
```

Renvoie : Place (None if there is none)

#### `add_place`

```python
add_place(domicileId: str, place: Place)
```

```text
add a room or an exterior to a domicile
```

Renvoie : bool (False if the domicile does not exist, if the place is not conform or already in a domicile)

#### `remove_place`

```python
remove_place(placeId: str)
```

```text
remove a place from its domicile
(its devices are not changed: their manager must give them another place)
```

Renvoie : bool (False if it does not exist)

#### `update_place`

```python
update_place(place: Place)
```

```text
save a copy of a place given by the manager, after its modification (name, type, dimensions, floor...)

    example:
        room = manager.get_place(placeId)
        room.placeName = "Salon"
        manager.update_place(room)
```

Renvoie : bool (False if it does not exist or if it is not conform)

#### `get_place_operation`

```python
get_place_operation(operation: str, place: Place)
```

```text
get the name of the operation of the class of a place: a room has its own events

    example:
        "placeRenamed", room -> "roomRenamed"
```

Renvoie : str

#### `create_domicile_events`

```python
create_domicile_events(oldDomicile: Domicile, newDomicile: Domicile)
```

```text
create the events of what changed in a domicile, used also by DomicileMonitor
(oldDomicile: None for a new domicile, newDomicile: None for a removed domicile)
```

Renvoie : list(Event) (\[\] without change)

#### `create_domicile_event`

```python
create_domicile_event(operation: str, domicile: Domicile = None, subEvent: str = '', place: Place = None, domicileId: str = '', attributeName: str = '', newValue=None, placeId: str = '')
```

```text
create an event about a domicile
(domicileId and placeId: used if the domicile or the place is not known, attributeName and newValue: value asked)
```

Renvoie : Event

#### `create_place_event`

```python
create_place_event(operation: str, place: Place = None, subEvent: str = '')
```

```text
create an event about a place, in the class of its category (room, exterior...)
```

Renvoie : Event

#### `emit_domicile_event`

```python
emit_domicile_event(operation: str, domicile: Domicile = None, subEvent: str = '', place: Place = None, domicileId: str = '', attributeName: str = '', newValue=None, placeId: str = '')
```

```text
create an event about a domicile and emit it (see create_domicile_event)
```

Renvoie : bool (False if on\_event failed)

#### `emit_place_event`

```python
emit_place_event(operation: str, place: Place = None, subEvent: str = '')
```

```text
create an event about a place and emit it
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `get_event_classes`, `get_event_text`

## HomeAutomationDeviceManager

Fichier : [`classes/homeAutomation/homeAutomationManagers/homeAutomationDeviceManager.py`](../../../classes/homeAutomation/homeAutomationManagers/homeAutomationDeviceManager.py) · Hérite de : `HomeAutomationManager`

```text
class which manages the devices of the domicile: list, storage, contents asked and confirmed

    it never speaks to a device:
        a program asks a content with request_value, the protocol of the device receives the event HomeAutomationDeviceValueRequested (or reads get_waiting_devices) and sends it
        when the device answers, its protocol calls confirm_value, set_device_reachable or set_device_unreachable

    each change of the list or of the informations of a device is saved immediately
    the contents given by the devices change often: they are saved by save_device and save_devices, and with each other change
    the contents asked are never saved: an old order must not open a door after a restart

    the parts of a MultiDevice are used like the other devices, with their own uuid: request_value, confirm_value, update_device...
    (there is only one real device: if a part gives a sign, the whole device answers, and it is always saved entirely)

    only one manager uses a storage of devices: another program must ask this one

    example:
        storage = EncryptedElementStorage(storageName="homeAutomationDevices", storagePath=EncryptedElementStorage.get_storage_path("homeAutomationDevices", "devices.sen"))
        storage.open()

        manager = HomeAutomationDeviceManager(managerName="devices", logFilePath="logs/devices.log", readOnly=False)
        manager.open(storage)

        manager.add_device(lamp)
        manager.request_value(lamp.uuid, "brightness", 50)      -> asked by the user
        manager.confirm_value(lamp.uuid, "brightness", 50)      -> called by the protocol, the lamp has answered

    security:
        the address of a device and the contents of the secret values are never in the log, in an event or in an error
        they are in the storage: it must be encrypted
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `devicesCount` | non | number of devices of the manager (int) |

**Méthodes ajoutées par cette classe**

#### `load_devices`

```python
load_devices()
```

```text
read the devices of the storage, the ones of the manager are replaced
    - a damaged device is signaled and not loaded, it stays in the storage
    - the devices are not reachable and nothing is asked to them: an old order must not open a door after a restart
```

Renvoie : bool (False if the devices can not be read: the ones of the manager do not change)

#### `get_device`

```python
get_device(deviceUuid: str)
```

```text
get a device, or a part of a MultiDevice: it is the instance used by the manager, it shows the new values as soon as they are known
(use the methods of the manager for change it: they create the events and save it)
```

Renvoie : HomeAutomationDevice (None if the device is unknown)

#### `get_control_right`

```python
get_control_right(deviceUuid: str)
```

```text
get the right that a user needs for give an order to a device or to a part
(the manager does not know the users: the program checks the right, see execute of UserRightManager)

    example:
        rights.execute(session, [manager.get_control_right(lamp.uuid)], manager.request_value, lamp.uuid, "on", True)
```

Renvoie : str ("" if the device is unknown: nobody has this right)

#### `get_multi_device`

```python
get_multi_device(partUuid: str)
```

```text
get the device which contains a part
```

Renvoie : MultiDevice (None if no device has this part)

#### `get_devices`

```python
get_devices()
```

```text
get all the devices, in the order of the alphabet: a MultiDevice is only one device, see get_devices_and_parts
```

Renvoie : list(HomeAutomationDevice)

#### `get_devices_and_parts`

```python
get_devices_and_parts()
```

```text
get all the devices and all the parts of the MultiDevice, in the order of the alphabet
```

Renvoie : list(HomeAutomationDevice)

#### `find_devices`

```python
find_devices(filters: dict)
```

```text
get the devices and the parts which have the awaited values, in the order of the alphabet

    example, the lights of the kitchen:
        manager.find_devices({"homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING, "homeAutomationDevicePlaceId": kitchen.placeId})
```

Renvoie : list(HomeAutomationDevice) (\[\] if there is none, or if the filters are not conform)

#### `get_waiting_devices`

```python
get_waiting_devices(protocolName: str = '')
```

```text
method used by a protocol for get the devices and the parts which have something to receive, see get_waiting_values of the device
(protocolName: "" for all the protocols)
```

Renvoie : list(HomeAutomationDevice)

#### `get_place_measures`

```python
get_place_measures(placeId: str)
```

```text
get what the sensors of a place measure now: temperature, humidity...
```

Renvoie : dict ({type: {"value": int or float (None: unknown), "unit": str, "sensorsCount": int, "answeringSensorsCount": int}})

#### `get_place_measure`

```python
get_place_measure(placeId: str, measureType: str)
```

```text
get one measure of a place

    example, the temperature of the kitchen:
        manager.get_place_measure(kitchen.placeId, MEASURE_SENSOR_TEMPERATURE)
```

Renvoie : int or float (None if it is unknown)

#### `get_place_detections`

```python
get_place_detections(placeId: str)
```

```text
get what the sensors of a place detect now: motion, open window...
```

Renvoie : dict ({type: {"isDetected": bool (None: unknown), "sensorsCount": int, "answeringSensorsCount": int}})

#### `get_place_detection`

```python
get_place_detection(placeId: str, detectionType: str)
```

```text
know if something is detected in a place
```

Renvoie : bool (None if it is unknown)

#### `get_place_wanted_temperature`

```python
get_place_wanted_temperature(placeId: str)
```

```text
get the temperature wanted in a place, in °C: the one confirmed by its thermostats, the average if they are different
```

Renvoie : int or float (None if it is unknown: no thermostat, or no thermostat which answers)

#### `set_place_wanted_temperature`

```python
set_place_wanted_temperature(placeId: str, temperature: float)
```

```text
ask a temperature to all the thermostats of a place, in °C (converted for a thermostat in °F)
(nothing is kept in the place: the thermostats know their temperature. A disabled thermostat is ignored)

    example:
        manager.set_place_wanted_temperature(kitchen.placeId, 19.5)
```

Renvoie : bool (False if the place has no thermostat, or if at least one of them refuses: the others receive the order)

#### `add_device`

```python
add_device(device: HomeAutomationDevice)
```

```text
add a device and save it: the manager uses this instance
```

Renvoie : bool (False if the device is locked or not conform, if it is already known, or if it can not be saved)

#### `remove_device`

```python
remove_device(deviceUuid: str)
```

```text
remove a device, from the storage too (a part is removed from its device, see remove_part)
```

Renvoie : bool (False if the device is unknown, or if the storage can not be written)

#### `update_device`

```python
update_device(deviceUuid: str, updateData: dict)
```

```text
change the informations of a device and save them, the device does not change if a value is bad

    example:
        manager.update_device(lamp.uuid, {"homeAutomationDeviceName": "big lamp", "homeAutomationDevicePlaceId": kitchen.placeId})
```

Renvoie : bool (False if the device is unknown, if a value is bad, or if the device can not be saved)

#### `save_device`

```python
save_device(deviceUuid: str)
```

```text
save a device with its last confirmed values
(they are not saved at each change: the memory card of a Raspberry Pi would be used too quickly)
```

Renvoie : bool

#### `save_devices`

```python
save_devices()
```

```text
save all the devices with their last confirmed values, for example before the end of the program
```

Renvoie : bool (False if at least one device is not saved)

#### `add_part`

```python
add_part(deviceUuid: str, part: HomeAutomationDevice)
```

```text
add a part to a MultiDevice and save it, for example when the protocol discovers what the device can do
```

Renvoie : bool (False if the device is unknown or is not a MultiDevice, or if the part is not accepted or already known)

#### `remove_part`

```python
remove_part(deviceUuid: str, partUuid: str)
```

```text
remove a part of a MultiDevice and save the device
```

Renvoie : bool (False if the device or the part is unknown, or if the device can not be saved)

#### `set_protocol_device`

```python
set_protocol_device(deviceUuid: str, protocolDevice: ProtocolDevice)
```

```text
method used by the protocol for give to a device what it knows about it (sleep, firmware, security...), and save it
(None: the informations of the protocol are removed. A part has none of them: only the whole device speaks)
```

Renvoie : bool (False if the device is unknown or is a part, or if the ProtocolDevice is not the one of its protocol)

#### `update_protocol_device`

```python
update_protocol_device(deviceUuid: str, updateData: dict)
```

```text
method used by the protocol for change its informations about a device and save them, they do not change if a value is bad

    example:
        manager.update_protocol_device(lamp.uuid, {"protocolDeviceFirmwareVersion": "2.3"})
```

Renvoie : bool (False if the device is unknown or has no ProtocolDevice, if a value is bad, or if the device can not be saved)

#### `add_device_value`

```python
add_device_value(deviceUuid: str, value: HomeAutomationDeviceValue)
```

```text
give a new value to a device and save it, for example when the protocol discovers what the device can do
```

Renvoie : bool (False if the device is unknown, if the value is not conform or if its key is already used)

#### `remove_device_value`

```python
remove_device_value(deviceUuid: str, key: str)
```

```text
remove a value of a device and save the device
```

Renvoie : bool (False if the device is unknown, or if it does not have the value)

#### `request_value`

```python
request_value(deviceUuid: str, key: str, content)
```

```text
ask a new content for a value of a device: on_event receives HomeAutomationDeviceValueRequested, and the protocol sends it
(refused if the device does not answer: the order would be done later, when nobody waits for it anymore)
(a device can forget another order by itself: a cover which must stop forgets the position asked, the event HomeAutomationDeviceValueRequestCancelled says it)

    example:
        manager.request_value(lamp.uuid, "brightness", 50)
```

Renvoie : bool (False if the device or the value is unknown, if the device does not answer or if it does not accept the content)

#### `cancel_request`

```python
cancel_request(deviceUuid: str, key: str)
```

```text
forget the content asked for a value of a device
(if the protocol already sent it, the device can still do it)
```

Renvoie : bool (False if the device or the value is unknown, or if nothing is asked)

#### `confirm_value`

```python
confirm_value(deviceUuid: str, key: str, content)
```

```text
method used by the protocol for note the content given by a device: the device answers, it is reachable too
    - the content is the one asked: HomeAutomationDeviceValueConfirmed
    - the content is another one, somebody used the button of the device for example: HomeAutomationDeviceValueChanged
    - the content is the same as before: no event, except if it is an action (button pressed twice)
    - the class of the device can add an event which says more, see get_state_events: HomeAutomationDeviceTurnedOn, HomeAutomationDeviceDetectionStarted...
```

Renvoie : bool (False if the device or the value is unknown, or if the content does not have the awaited type)

#### `set_device_reachable`

```python
set_device_reachable(deviceUuid: str)
```

```text
method used by the protocol for note that a device gives a sign, now
(the event HomeAutomationDeviceReachable is only created if the device did not answer before)
(if a part gives a sign, it is the whole device which answers)
```

Renvoie : bool (False if the device is unknown or locked)

#### `set_device_unreachable`

```python
set_device_unreachable(deviceUuid: str, reason: str = '')
```

```text
method used by the protocol for note that a device does not answer anymore
(reason: short text written in the event, never an address)
(if a part does not answer, it is the whole device which does not answer)
```

Renvoie : bool (False if the device is unknown or locked)

#### `search_device`

```python
search_device(deviceUuid: str)
```

```text
method used by the methods which change a device: a device not found is an event
```

Renvoie : HomeAutomationDevice (None if the manager is locked or if the device is unknown)

#### `search_value`

```python
search_value(deviceUuid: str, key: str)
```

```text
method used by the methods which change a value: a device or a value not found is an event
```

Renvoie : tuple (HomeAutomationDevice, HomeAutomationDeviceValue) (None in place of the one which is not found)

#### `is_device_active`

```python
is_device_active(device: HomeAutomationDevice)
```

```text
know if a device can receive orders: a part is disabled too if its device is disabled
```

Renvoie : bool

#### `is_uuid_used`

```python
is_uuid_used(device: HomeAutomationDevice)
```

```text
know if a device, or one of its parts, is already in the manager under another instance or in another device
```

Renvoie : bool

#### `is_address_used`

```python
is_address_used(device: HomeAutomationDevice)
```

```text
know if another device of the manager is the same real device
```

Renvoie : bool

#### `get_backups`

```python
get_backups(device: HomeAutomationDevice)
```

```text
method used before a change for keep the informations of a device and of its parts
```

Renvoie : list(tuple (HomeAutomationDevice, dict)) (the device is the first one)

#### `restore_backups`

```python
restore_backups(backups: list)
```

```text
method used after a refused change for give back to a device and to its parts their informations, see get_backups
```

Renvoie : None

#### `save_record`

```python
save_record(device: HomeAutomationDevice)
```

```text
write a device in the storage, without event (a part: its whole device is written)
```

Renvoie : bool

#### `set_event_multi_device`

```python
set_event_multi_device(event: Event, device: HomeAutomationDevice)
```

```text
write in the extraData of an event about a part the uuid and the name of its device

    example of extraData:
        {"multiDeviceUuid": "...", "multiDeviceName": "double relay"}
```

Renvoie : None

#### `emit_device_event`

```python
emit_device_event(operation: str, device: HomeAutomationDevice = None, subEvent: str = '', valueKey: str = '')
```

```text
create an event about a device and emit it: it is written in the log and given to on_event
    - device: None if the device is unknown
    - valueKey: key of the value concerned, only for the events which contain it
```

Renvoie : bool (False if on\_event failed)

#### `emit_protocol_event`

```python
emit_protocol_event(operation: str, device: HomeAutomationDevice, protocolDevice: ProtocolDevice = None, subEvent: str = '', attributeName: str = '', oldValue: str = '', newValue: str = '')
```

```text
create an event about the ProtocolDevice of a device and emit it, its extraData contains the uuid and the name of the device

    example of extraData:
        {"homeAutomationDeviceUuid": "...", "homeAutomationDeviceName": "lamp"}
```

Renvoie : bool (False if on\_event failed)

#### `emit_value_event`

```python
emit_value_event(operation: str, device: HomeAutomationDevice, value: HomeAutomationDeviceValue, oldContent, newContent, subEvent: str = '')
```

```text
create an event about a value of a device and emit it: it contains the old content and the new one, except if the value is secret
```

Renvoie : bool (False if on\_event failed)

#### `emit_state_events`

```python
emit_state_events(device: HomeAutomationDevice, value: HomeAutomationDeviceValue, oldContent)
```

```text
create the events which describe the change of a content, asked to the class of the device: light turned on, motion detected, button pressed...
(an error in the class of a mod, or an unknown name of event, does not stop the manager)
```

Renvoie : bool (False if an event can not be created, or if on\_event failed)

#### `emit_device_updated`

```python
emit_device_updated(device: HomeAutomationDevice, oldAttributes: dict, updateData: dict)
```

```text
method used by update_device for create the event of the changed informations, with their old and new values in its extraData
(the address and the other hidden informations of the device are never in the event)

    example of extraData:
        {"oldValues": {"homeAutomationDeviceName": "lamp"}, "newValues": {"homeAutomationDeviceName": "big lamp"}}
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `open`, `get_event_classes`, `get_event_text`

## LockController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lockControllers/lockController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lockControllers/lockController.py) · Hérite de : `ControllableDevice`

```text
class which describes the lock of a door: it is locked, unlocked, and it can say that it is jammed
    (lock and unlock, written in MainClass, protect the class against the modifications: for the door, use lock_door and unlock_door)
    (it has its own role, locking: an order given to the lights or to the relays of a place never unlocks a door)
    (the codes of the keyboard of a lock are not managed: a mod which adds them must use a secret value)

    example:
        lock = LockController(homeAutomationDeviceName="front door", readOnly=False)
        lock.lock_door()                        -> asked by the user
        lock.confirm_value("doorLocked", True)  -> the lock has answered
        lock.is_door_locked()                   -> True
```

**Méthodes ajoutées par cette classe**

#### `is_door_locked`

```python
is_door_locked()
```

```text
know if the door is locked, it is the last state given by the lock
```

Renvoie : bool (False if the state is unknown)

#### `is_jammed`

```python
is_jammed()
```

```text
know if the lock could not finish its movement: the door is perhaps not locked
```

Renvoie : bool (False if it is unknown)

#### `lock_door`

```python
lock_door()
```

```text
ask to lock the door
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

#### `unlock_door`

```python
unlock_door()
```

```text
ask to unlock the door
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_control_right`, `get_state_events`

## MeasureSensor

Fichier : [`classes/homeAutomation/homeAutomationDevices/sensors/measureSensor.py`](../../../classes/homeAutomation/homeAutomationDevices/sensors/measureSensor.py) · Hérite de : `Sensor`

```text
class which describes a sensor which gives a number: temperature, humidity, luminosity, consumption...
    (a real sensor often gives several measures: add the other ones with add_value)

    example:
        sensor = MeasureSensor(measureSensorType=MEASURE_SENSOR_TEMPERATURE, homeAutomationDeviceName="bedroom", readOnly=False)
        sensor.confirm_value("measure", 21.5)
        sensor.get_measure(), sensor.get_unit() -> 21.5, "°C"
```

**Paramètres de création ajoutés par cette classe**

- `measureSensorType: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `measureSensorType` | oui | what the sensor measures, see MEASURE\_SENSOR\_TYPES in globalValues (any other text is accepted), "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `get_basic_value`

```python
get_basic_value()
```

```text
get the value which contains the measure
```

Renvoie : HomeAutomationDeviceNumberValue (None if the sensor does not have it, or if it is not a number)

#### `get_measure`

```python
get_measure()
```

```text
get the last measure given by the sensor
```

Renvoie : int or float (None if it is unknown)

#### `get_unit`

```python
get_unit()
```

```text
get the unit of the measure
```

Renvoie : str ("" if it is unknown)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_attributes_values`, `update`, `to_dict`, `from_dict`

## OnOffControllableDevice

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/onOffControllableDevice.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/onOffControllableDevice.py) · Hérite de : `ControllableDevice`

```text
class mother of all the devices which can be turned on and turned off: switches, lights...
```

**Méthodes ajoutées par cette classe**

#### `is_on`

```python
is_on()
```

```text
know if the device is on, it is the last state given by the device
```

Renvoie : bool (False if the state is unknown)

#### `turn_on`

```python
turn_on()
```

```text
ask to the device to turn on
```

Renvoie : bool (False if the device is locked)

#### `turn_off`

```python
turn_off()
```

```text
ask to the device to turn off
```

Renvoie : bool (False if the device is locked)

#### `toggle`

```python
toggle()
```

```text
ask the opposite state: a device which is on is turned off, the others are turned on
```

Renvoie : bool (False if the device is locked)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_state_events`

## ProtocolManager

Fichier : [`classes/homeAutomation/homeAutomationManagers/protocolManager.py`](../../../classes/homeAutomation/homeAutomationManagers/protocolManager.py) · Hérite de : `HomeAutomationManager`

```text
class which manages the protocols of a program: list, choices of the user, start, stop, orders for the devices

    each protocol can be activated or disabled by the user, his choice is saved: start_protocols only starts the active ones
    there is only one protocol by name: a device knows its protocol by its homeAutomationDeviceProtocolName

    the program gives to treat_event the events of the HomeAutomationDeviceManager: each order is then sent by the protocol of the device
    the orders of a protocol are sent one after the other in their own thread: a slow protocol never blocks the devices or the other protocols

    the protocol of a mod which is disabled is not loaded, its record stays in the storage: it comes back with its mod

    example:
        class MyDeviceManager(HomeAutomationDeviceManager):
            def on_event(self, event):
                protocolManager.treat_event(event)

        storage = EncryptedElementStorage(storageName="protocols", storagePath=EncryptedElementStorage.get_storage_path("protocols", "protocols.sen"))
        storage.open()

        protocolManager = ProtocolManager(managerName="protocols", logFilePath="logs/protocols.log", readOnly=False)
        protocolManager.set_device_manager(deviceManager)
        protocolManager.open(storage)

        if protocolManager.get_protocol_by_name("garden") is None:
            protocolManager.add_protocol(GardenProtocol(protocolName="garden", readOnly=False))

        protocolManager.start_protocols()
        protocolManager.activate_protocol(protocolManager.get_protocol_by_name("garden").uuid)      -> asked by the user
        deviceManager.request_value(lamp.uuid, "on", True)      -> sent by the protocol of the lamp

        protocolManager.start_search(protocolManager.get_protocol_by_name("garden").uuid)      -> search of new devices
        newDevice = protocolManager.get_new_devices()[0]
        protocolManager.accept_new_device(newDevice.uuid, {"homeAutomationDeviceName": "garden pump", "homeAutomationDevicePlaceId": garden.placeId})

    security:
        the settings of a protocol can contain the keys of its network: they are never in the log, in an event or in an error
        they are in the storage: it must be encrypted
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `protocolsCount` | non | number of protocols known by the manager (int) |
| `startedProtocolsCount` | non | number of protocols connected to their hardware (int) |

**Méthodes ajoutées par cette classe**

#### `get_protocol_classes` *(statique)*

```python
get_protocol_classes()
```

```text
get the classes of protocols which can be added: the daughters of Protocol already imported, the ones of the mods too
```

Renvoie : dict ({name of the class: class})

#### `get_protocol_record` *(statique)*

```python
get_protocol_record(protocol: Protocol)
```

```text
get the dict to save for a protocol: its settings and the name of its class
```

Renvoie : dict ({} if the protocol is not conform)

#### `build_protocol` *(statique)*

```python
build_protocol(record: dict)
```

```text
build again a protocol from its record: it is stopped
```

Renvoie : Protocol (None if the record is damaged, or if the class of the mod is not loaded)

#### `load_protocols`

```python
load_protocols()
```

```text
read the protocols of the storage, the ones of the manager are replaced
    - a damaged protocol, or the one of a disabled mod, is signaled and not loaded: it stays in the storage
```

Renvoie : bool (False if the protocols can not be read, or if one is not stopped: the ones of the manager do not change)

#### `set_device_manager`

```python
set_device_manager(deviceManager: HomeAutomationDeviceManager)
```

```text
give the manager of the devices to all the protocols, and to the ones which will be added
```

Renvoie : bool (False if the class is locked, if a protocol is not stopped, or if it is not a HomeAutomationDeviceManager)

#### `get_device_manager`

```python
get_device_manager()
```

```text
get the manager of the devices given to the protocols
```

Renvoie : HomeAutomationDeviceManager (None if it is not given)

#### `get_protocol`

```python
get_protocol(protocolUuid: str)
```

```text
get a protocol: it is the instance used by the manager, it shows its status as soon as it changes
(use the methods of the manager for change it: they create the events and save it)
```

Renvoie : Protocol (None if the protocol is unknown)

#### `get_protocol_by_name`

```python
get_protocol_by_name(protocolName: str)
```

```text
get a protocol from its name, example: "zwave"
```

Renvoie : Protocol (None if the name is unknown)

#### `get_protocols`

```python
get_protocols()
```

```text
get all the protocols, in the order of the alphabet
```

Renvoie : list(Protocol)

#### `get_active_protocols`

```python
get_active_protocols()
```

```text
get the protocols wanted by the user, in the order of the alphabet
```

Renvoie : list(Protocol)

#### `get_started_protocols`

```python
get_started_protocols()
```

```text
get the protocols connected to their hardware, in the order of the alphabet
```

Renvoie : list(Protocol)

#### `get_device_protocol`

```python
get_device_protocol(deviceUuid: str)
```

```text
get the protocol which speaks to a device, or to a part of a device
```

Renvoie : Protocol (None if the device or its protocol is unknown)

#### `are_protocols_stopped`

```python
are_protocols_stopped()
```

```text
know if no protocol uses its hardware
```

Renvoie : bool

#### `add_protocol`

```python
add_protocol(protocol: Protocol)
```

```text
add a protocol and save it: the manager uses this instance, and gives it the manager of the devices
(it is not started: see activate_protocol and start_protocol)
```

Renvoie : bool (False if the protocol is locked, not stopped or not conform, if its name is already used, or if it can not be saved)

#### `link_protocol`

```python
link_protocol(protocol: Protocol)
```

```text
method used by add_protocol and load_protocols for put a protocol in the list, follow its events and give it the manager of the devices
```

Renvoie : None

#### `remove_protocol`

```python
remove_protocol(protocolUuid: str)
```

```text
remove a protocol, from the storage too: it is stopped before
(its devices stay in their manager, without protocol for speak to them)
```

Renvoie : bool (False if the protocol is unknown or can not stop, or if the storage can not be written)

#### `update_protocol`

```python
update_protocol(protocolUuid: str, updateData: dict)
```

```text
change the settings of a protocol and save them, the protocol does not change if a value is bad
(the event only gives the names of the changed settings: a value can be a key of the network)
```

Renvoie : bool (False if the protocol is unknown or not stopped, if a value is bad, if the name is already used, or if it can not be saved)

#### `activate_protocol`

```python
activate_protocol(protocolUuid: str)
```

```text
method used when the user wants a protocol: his choice is saved, then the protocol starts
(if the hardware does not answer, the protocol stays active: it will be started by the ProtocolMonitor, or by the next start_protocols)
```

Renvoie : bool (False if the protocol is unknown, or if the choice can not be saved. See protocolIsStarted for the start)

#### `disable_protocol`

```python
disable_protocol(protocolUuid: str)
```

```text
method used when the user does not want a protocol anymore: it is stopped, then his choice is saved
```

Renvoie : bool (False if the protocol is unknown or can not stop, or if the choice can not be saved)

#### `start_protocol`

```python
start_protocol(protocolUuid: str)
```

```text
start an active protocol, for example after a lost connection
```

Renvoie : bool (False if the protocol is unknown, disabled or already started, or if its hardware does not answer)

#### `start_protocols`

```python
start_protocols()
```

```text
method used at the start of the program for start all the protocols wanted by the user
(a protocol which does not start never prevents the other ones from starting)
```

Renvoie : bool (False if at least one active protocol is not started)

#### `stop_protocol`

```python
stop_protocol(protocolUuid: str)
```

```text
stop a protocol until the next start: the choice of the user does not change, see disable_protocol
```

Renvoie : bool (False if the protocol is unknown or not started, or if its hardware can not be closed)

#### `stop_protocols`

```python
stop_protocols()
```

```text
method used at the end of the program for close the hardware of all the protocols
```

Renvoie : bool (False if at least one protocol is not stopped)

#### `release_protocol`

```python
release_protocol(protocol: Protocol)
```

```text
method used by the methods which need a stopped protocol: it is stopped if it is not already
```

Renvoie : bool (True if the protocol is stopped)

#### `start_search`

```python
start_search(protocolUuid: str, duration: float = 0)
```

```text
search the new devices of a protocol, the search stops alone at the end of the duration
(duration: in seconds)
```

Renvoie : bool (False if the protocol is unknown or not started, or if it can not search)

#### `stop_search`

```python
stop_search(protocolUuid: str)
```

```text
stop the search of a protocol before the end of its duration
```

Renvoie : bool (False if the protocol is unknown, if it does not search, or if its hardware still searches)

#### `get_searching_protocols`

```python
get_searching_protocols()
```

```text
get the protocols which search new devices now, in the order of the alphabet
```

Renvoie : list(Protocol)

#### `get_new_devices`

```python
get_new_devices()
```

```text
get the devices found by all the protocols, which wait for the choice of the user
```

Renvoie : list(HomeAutomationDevice)

#### `get_new_device_protocol`

```python
get_new_device_protocol(deviceUuid: str)
```

```text
get the protocol which found a new device
```

Renvoie : Protocol (None if no protocol found this device)

#### `accept_new_device`

```python
accept_new_device(deviceUuid: str, updateData: dict = None)
```

```text
method used when the user wants a device found: it receives its name, its place... then it joins the devices
```

Renvoie : bool (False if the device is unknown, if a value is bad, or if the device can not be saved: it still waits)

#### `refuse_new_device`

```python
refuse_new_device(deviceUuid: str)
```

```text
method used when the user does not want a device found: it is not given anymore until the next search
```

Renvoie : bool (False if the device is unknown)

#### `search_new_device_protocol`

```python
search_new_device_protocol(deviceUuid: str)
```

```text
method used by accept_new_device and refuse_new_device: a device not found is an event
```

Renvoie : Protocol (None if the manager is locked or if no protocol found this device)

#### `treat_event`

```python
treat_event(event: Event)
```

```text
give an event of the HomeAutomationDeviceManager to the protocols: a content asked is sent to its device
(it only notes the order and ends immediately: it can be called by the on_event of the HomeAutomationDeviceManager)
```

Renvoie : bool (True if the event is an order and if its protocol will send it)

#### `add_order`

```python
add_order(protocol: Protocol, deviceUuid: str, key: str)
```

```text
method used by treat_event for put an order after the other ones of its protocol
(an order which already waits is not added: the protocol sends the last content asked)
```

Renvoie : None

#### `send_orders`

```python
send_orders(protocol: Protocol)
```

```text
method executed in the thread of a protocol: it sends its orders one after the other, and ends when there are no more
(the result of each order is an event of the protocol: ProtocolValueSent or FailedSendProtocolValue)
```

Renvoie : None

#### `take_order`

```python
take_order(protocol: Protocol)
```

```text
method used by send_orders for take the next order of a protocol: without order, its thread is forgotten
```

Renvoie : tuple (uuid of the device, key of the value) (None if there is no order)

#### `wait_orders`

```python
wait_orders(timeout: float = 0)
```

```text
wait until all the orders have left, for example before the end of the program
(timeout: maximum duration in seconds)
```

Renvoie : bool (False if orders still wait)

#### `search_protocol`

```python
search_protocol(protocolUuid: str)
```

```text
method used by the methods which use a protocol: a protocol not found is an event
```

Renvoie : Protocol (None if the manager is locked or if the protocol is unknown)

#### `save_record`

```python
save_record(protocol: Protocol)
```

```text
write a protocol in the storage, without event
```

Renvoie : bool

#### `emit_protocol_event`

```python
emit_protocol_event(operation: str, protocol: Protocol = None, subEvent: str = '', extraData: dict = None)
```

```text
create an event about a protocol and emit it: it is written in the log and given to on_event
(the events of the protocols themselves, like ProtocolStarted, are given to on_event too)
```

Renvoie : bool (False if on\_event failed)

**Méthodes de ses mères réécrites par cette classe** : `open`, `get_event_classes`, `get_event_text`

## ThermostatController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/thermostatControllers/thermostatController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/thermostatControllers/thermostatController.py) · Hérite de : `ControllableDevice`

```text
class which describes a thermostat: it heats or cools until the wanted temperature
    (a thermostat without sensor, without mode...: remove the value with remove_value)
    (other limits than 5 to 30 °C: change them with the value, get_value(HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE).set_limits)
    (its temperature is used for the one of its place, and the wanted temperature of a place is the one of its thermostats, see HomeAutomationDeviceManager)

    example:
        thermostat = ThermostatController(homeAutomationDeviceName="living room", readOnly=False)
        thermostat.set_mode(THERMOSTAT_HEAT)
        thermostat.set_wanted_temperature(19.5)
        thermostat.confirm_value("temperature", 18.2)
        thermostat.get_temperature()            -> 18.2
```

**Méthodes ajoutées par cette classe**

#### `is_heating`

```python
is_heating()
```

```text
know if the heating works now
```

Renvoie : bool (False if it is unknown)

#### `get_temperature`

```python
get_temperature()
```

```text
get the last temperature measured by the thermostat
```

Renvoie : int or float (None if it is unknown)

#### `get_wanted_temperature`

```python
get_wanted_temperature()
```

```text
get the wanted temperature, the last one confirmed by the thermostat
```

Renvoie : int or float (None if it is unknown)

#### `set_wanted_temperature`

```python
set_wanted_temperature(temperature: float)
```

```text
ask a wanted temperature, in the unit of the thermostat
```

Renvoie : bool (False if the thermostat is locked, if it does not have the value or if the number is out of its limits)

#### `get_mode`

```python
get_mode()
```

```text
get the last mode given by the thermostat
```

Renvoie : str (see THERMOSTAT\_MODES in globalValues, None if it is unknown)

#### `set_mode`

```python
set_mode(mode: str)
```

```text
ask a mode: off, heat, cool or auto
```

Renvoie : bool (False if the thermostat is locked, if it does not have modes or if it does not know this one)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_control_right`, `get_state_events`

## ValveController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/valveControllers/valveController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/valveControllers/valveController.py) · Hérite de : `ControllableDevice`

```text
class which describes a valve: it opens and closes the arrival of the water, of the gas...
    (it has no role by default: an order given to all the waterings of the domicile must not open the valve of the gas, the user chooses its role)

    example:
        valve = ValveController(homeAutomationDeviceName="main water", valveType=VALVE_WATER, readOnly=False)
        valve.close_valve()                     -> asked by the user, or by a scenario after a leak
        valve.confirm_value("valveOpen", False) -> the valve has answered
        valve.is_open()                         -> False
```

**Paramètres de création ajoutés par cette classe**

- `valveType: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `valveType` | oui | what goes through the valve, see VALVE\_TYPES in globalValues (any other text is accepted), "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `is_open`

```python
is_open()
```

```text
know if the valve is open, it is the last state given by the valve
```

Renvoie : bool (False if the state is unknown)

#### `open_valve`

```python
open_valve()
```

```text
ask to open the valve
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

#### `close_valve`

```python
close_valve()
```

```text
ask to close the valve
```

Renvoie : bool (False if the device is locked, or if it does not have the value)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_state_events`, `get_attributes_values`, `update`, `to_dict`, `from_dict`

## LightController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/lightController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/lightController.py) · Hérite de : `OnOffControllableDevice`

```text
class mother of all the lights: they are turned on, turned off, and their brightness can be changed
    (a light without brightness: remove its value with remove_value(HOME_AUTOMATION_VALUE_BRIGHTNESS))
```

**Méthodes ajoutées par cette classe**

#### `has_brightness`

```python
has_brightness()
```

```text
know if the brightness of the light can be changed
```

Renvoie : bool

#### `get_brightness`

```python
get_brightness()
```

```text
get the last brightness given by the light, in %
```

Renvoie : int or float (None if it is unknown)

#### `set_brightness`

```python
set_brightness(brightness: float)
```

```text
ask a brightness to the light, in % (0 to 100)
```

Renvoie : bool (False if the light is locked, if it has no brightness or if the number is not conform)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_control_right`

## MultiSensor

Fichier : [`classes/homeAutomation/homeAutomationDevices/multiDevices/multiSensor.py`](../../../classes/homeAutomation/homeAutomationDevices/multiDevices/multiSensor.py) · Hérite de : `MultiDevice`, `Sensor`

```text
class which describes a device with several sensors: motion, temperature, humidity, luminosity...
    (it is a MultiDevice and a Sensor at the same time: its parts are only sensors)

    example:
        motion = BinarySensor(binarySensorType=BINARY_SENSOR_MOTION, readOnly=False)
        temperature = MeasureSensor(measureSensorType=MEASURE_SENSOR_TEMPERATURE, readOnly=False)
        sensor = MultiSensor(multiDeviceParts=[motion, temperature], homeAutomationDeviceName="sensor of the living room", readOnly=False)

        sensor.get_measure(MEASURE_SENSOR_TEMPERATURE)  -> 21.5
        sensor.is_detected(BINARY_SENSOR_MOTION)        -> True
```

**Méthodes ajoutées par cette classe**

#### `get_sensor`

```python
get_sensor(sensorType: str)
```

```text
get the first part which detects or measures something
```

Renvoie : BinarySensor or MeasureSensor (None if the device does not have it)

#### `get_measure`

```python
get_measure(measureSensorType: str)
```

```text
get the last measure of a type given by the device
```

Renvoie : int or float (None if it is unknown)

#### `is_detected`

```python
is_detected(binarySensorType: str)
```

```text
know if the device detects something: motion, leak...
```

Renvoie : bool (False if the state is unknown)

**Méthodes de ses mères réécrites par cette classe** : `get_part_classes`

## RemoteController

Fichier : [`classes/homeAutomation/homeAutomationDevices/sensors/buttonControllers/remoteController.py`](../../../classes/homeAutomation/homeAutomationDevices/sensors/buttonControllers/remoteController.py) · Hérite de : `ButtonController`

```text
class which describes a remote control: several buttons, each one with its own gestures

    example:
        remote = RemoteController(buttonsCount=4, homeAutomationDeviceName="living room remote", readOnly=False)
        remote.confirm_value("button3", BUTTON_SWIPE_UP)
        remote.get_last_gesture(3)              -> "swipeUp"
```

**Paramètres de création ajoutés par cette classe**

- `buttonsCount: int = 1`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `buttonsCount` | non | number of buttons, counted in the values of the device (int) |

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`

## SirenController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/sirenControllers/sirenController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/sirenControllers/sirenController.py) · Hérite de : `OnOffControllableDevice`

```text
class which describes a siren: it is turned on, turned off, and its volume can be changed
    (the class counts nothing: the program which controls the siren turns it off at the end of its maximum duration)
    (a siren without volume: remove its value with remove_value(HOME_AUTOMATION_VALUE_VOLUME))

    example:
        siren = SirenController(homeAutomationDeviceName="garage siren", sirenMaximumDuration=180, readOnly=False)
        siren.set_volume(80)
        siren.turn_on()
        siren.has_maximum_duration()            -> True: the siren must be turned off after 180 seconds
```

**Paramètres de création ajoutés par cette classe**

- `sirenMaximumDuration: float = 0.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `sirenMaximumDuration` | oui | duration in seconds after which the siren must be turned off, 0 if there is no limit (float) |

**Méthodes ajoutées par cette classe**

#### `has_maximum_duration`

```python
has_maximum_duration()
```

```text
know if the siren must be turned off after some time
```

Renvoie : bool

#### `has_volume`

```python
has_volume()
```

```text
know if the volume of the siren can be changed
```

Renvoie : bool

#### `get_volume`

```python
get_volume()
```

```text
get the last volume given by the siren, in %
```

Renvoie : int or float (None if it is unknown)

#### `set_volume`

```python
set_volume(volume: float)
```

```text
ask a volume to the siren, in % (0 to 100)
```

Renvoie : bool (False if the siren is locked, if it has no volume or if the number is not conform)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_control_right`, `get_attributes_values`, `update`, `to_dict`, `from_dict`

## Switch

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/switches/switch.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/switches/switch.py) · Hérite de : `OnOffControllableDevice`

```text
class which describes a switch: it turns on and turns off what is connected to it

    example:
        switch = Switch(homeAutomationDeviceName="fan", readOnly=False)
        switch.turn_on()                        -> asked by the user
        switch.confirm_value("on", True)        -> the switch has answered
        switch.is_on()                          -> True
```

## LedStrip

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/ledStrip.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/ledStrip.py) · Hérite de : `LightController`

```text
class which describes a led strip

    example:
        strip = LedStrip(homeAutomationDeviceName="kitchen worktop", ledStripLength=2.5, ledStripLedCount=150, readOnly=False)
        strip.turn_on()
```

**Paramètres de création ajoutés par cette classe**

- `ledStripLength: float = 0.0`
- `ledStripLedCount: int = 0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `ledStripLength` | oui | length of the strip in meters, 0 if it is unknown (float) |
| `ledStripLedCount` | oui | number of leds of the strip, 0 if it is unknown (int) |

**Méthodes de ses mères réécrites par cette classe** : `get_attributes_values`, `update`, `to_dict`, `from_dict`

## LightBulb

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/lightBulb.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/lightBulb.py) · Hérite de : `LightController`

```text
class which describes a light bulb, or a spot

    example:
        bulb = LightBulb(homeAutomationDeviceName="bedside lamp", lightBulbSocket="E27", readOnly=False)
        bulb.set_brightness(30)
```

**Paramètres de création ajoutés par cette classe**

- `lightBulbSocket: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `lightBulbSocket` | oui | socket of the bulb, example: "E27", "GU10", "" if it is unknown (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_attributes_values`, `update`, `to_dict`, `from_dict`

## Plug

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/switches/plug.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/switches/plug.py) · Hérite de : `Switch`

```text
class which describes a plug: it turns on and turns off what is plugged in it, and it can measure its consumption
    (a plug which measures nothing: remove its values with remove_value(HOME_AUTOMATION_VALUE_POWER) and remove_value(HOME_AUTOMATION_VALUE_ENERGY))
    (its consumption is added to the one of its place, see get_place_measures of HomeAutomationDeviceManager)

    example:
        plug = Plug(homeAutomationDeviceName="washing machine", readOnly=False)
        plug.turn_on()                          -> asked by the user
        plug.confirm_value("power", 850)        -> given by the plug
        plug.get_power()                        -> 850
```

**Méthodes ajoutées par cette classe**

#### `has_measure`

```python
has_measure()
```

```text
know if the plug measures its consumption
```

Renvoie : bool

#### `get_power`

```python
get_power()
```

```text
get the power used now by what is plugged, in W (see the unit of the value)
```

Renvoie : int or float (None if it is unknown)

#### `get_energy`

```python
get_energy()
```

```text
get the energy used since the plug counts it, in kWh (see the unit of the value)
```

Renvoie : int or float (None if it is unknown)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`

## Relay

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/switches/relay.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/switches/relay.py) · Hérite de : `Switch`

```text
class which describes a relay: a switch which can close only for a short time (door, gate...)
    (the class counts nothing: the program which controls the relay turns it off at the end of the pulse)

    example:
        relay = Relay(relayPulseDuration=1, homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_DOOR_OPENING, readOnly=False)
        relay.has_pulse()                       -> True: the relay must be turned off after 1 second
```

**Paramètres de création ajoutés par cette classe**

- `relayPulseDuration: float = 0.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `relayPulseDuration` | oui | duration in seconds after which the relay must be turned off, 0 if it stays on (float) |

**Méthodes ajoutées par cette classe**

#### `has_pulse`

```python
has_pulse()
```

```text
know if the relay must be turned off just after it was turned on
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_attributes_values`, `update`, `to_dict`, `from_dict`

## RgbLightController

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/rgbLightControllers/rgbLightController.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/rgbLightControllers/rgbLightController.py) · Hérite de : `LightController`

```text
class mother of all the lights whose color can be changed
```

**Méthodes ajoutées par cette classe**

#### `get_color`

```python
get_color()
```

```text
get the last color given by the light
```

Renvoie : str (example: "#ff8800", None if it is unknown)

#### `set_color`

```python
set_color(color: str)
```

```text
ask a color to the light

    example:
        light.set_color("#ff8800")
```

Renvoie : bool (False if the light is locked or if the color is not conform)

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`

## RgbLedStrip

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/rgbLightControllers/rgbLedStrip.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/rgbLightControllers/rgbLedStrip.py) · Hérite de : `LedStrip`, `RgbLightController`

```text
class which describes a led strip whose color can be changed, the same for the whole strip
    (it is a LedStrip and a RgbLightController at the same time: it has the length of the first one and the color of the second one)

    example:
        strip = RgbLedStrip(homeAutomationDeviceName="television", ledStripLength=2, readOnly=False)
        strip.set_color("#0000ff")
```

## RgbLightBulb

Fichier : [`classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/rgbLightControllers/rgbLightBulb.py`](../../../classes/homeAutomation/homeAutomationDevices/controllableDevices/lightControllers/rgbLightControllers/rgbLightBulb.py) · Hérite de : `LightBulb`, `RgbLightController`

```text
class which describes a light bulb whose color can be changed
    (it is a LightBulb and a RgbLightController at the same time: it has the socket of the first one and the color of the second one)

    example:
        bulb = RgbLightBulb(homeAutomationDeviceName="living room", lightBulbSocket="E27", readOnly=False)
        bulb.set_color("#ff8800")
```
