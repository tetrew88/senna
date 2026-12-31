# Référence : Domotique : domicile et appareils

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Domicile`](#domicile) · [`ElementStorage`](#elementstorage) · [`HomeAutomationDevice`](#homeautomationdevice) · [`HomeAutomationDeviceValue`](#homeautomationdevicevalue) · [`HomeAutomationManager`](#homeautomationmanager) · [`Place`](#place) · [`ProtocolDevice`](#protocoldevice) · [`Scenario`](#scenario) · [`ScenarioAction`](#scenarioaction) · [`ControllableDevice`](#controllabledevice) · [`DeviceScenarioAction`](#devicescenarioaction) · [`DomicileManager`](#domicilemanager) · [`DomicileTool`](#domiciletool) · [`EncryptedElementStorage`](#encryptedelementstorage) · [`Exterior`](#exterior) · [`HomeAutomationDeviceBooleanValue`](#homeautomationdevicebooleanvalue) · [`HomeAutomationDeviceChoiceValue`](#homeautomationdevicechoicevalue) · [`HomeAutomationDeviceColorValue`](#homeautomationdevicecolorvalue) · [`HomeAutomationDeviceManager`](#homeautomationdevicemanager) · [`HomeAutomationDeviceNumberValue`](#homeautomationdevicenumbervalue) · [`HomeAutomationDeviceTextValue`](#homeautomationdevicetextvalue) · [`HomeAutomationDeviceTool`](#homeautomationdevicetool) · [`LaunchScenarioAction`](#launchscenarioaction) · [`MultiDevice`](#multidevice) · [`PlaceTool`](#placetool) · [`Room`](#room) · [`ScenarioManager`](#scenariomanager) · [`ScenarioTool`](#scenariotool) · [`Sensor`](#sensor) · [`WaitScenarioAction`](#waitscenarioaction) · [`ZwaveDevice`](#zwavedevice) · [`BinarySensor`](#binarysensor) · [`ButtonController`](#buttoncontroller) · [`MeasureSensor`](#measuresensor) · [`OnOffControllableDevice`](#onoffcontrollabledevice) · [`LightController`](#lightcontroller) · [`MultiSensor`](#multisensor) · [`RemoteController`](#remotecontroller) · [`Switch`](#switch) · [`LedStrip`](#ledstrip) · [`LightBulb`](#lightbulb) · [`Relay`](#relay) · [`RgbLightController`](#rgblightcontroller) · [`RgbLedStrip`](#rgbledstrip) · [`RgbLightBulb`](#rgblightbulb)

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

## HomeAutomationManager

Fichier : [`classes/homeAutomation/homeAutomationManagers/homeAutomationManager.py`](../../../classes/homeAutomation/homeAutomationManagers/homeAutomationManager.py) · Hérite de : `MainClass`

```text
class contained all basic information/functionality of the managers of the home (domiciles, devices...)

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
(imported here and not at the beginning of the file: these events import the class HomeAutomationManager)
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

## Scenario

Fichier : [`classes/homeAutomation/scenarios/scenario.py`](../../../classes/homeAutomation/scenarios/scenario.py) · Hérite de : `MainClass`

```text
class which describes a scenario: actions done one after the other (turn off the lights, wait, open the shutters...)

    it is launched by hand with run: run waits for the end of the actions, use run_scenario of ScenarioManager for keep a screen fluid
    an action which fails never stops the scenario: the next ones are done, and the failures are in scenarioLastFailures

    example:
        goodNight = Scenario(scenarioName="good night", readOnly=False)
        goodNight.add_action(ScenarioTool.create_brightness_action(20, SCENARIO_TARGET_DOMICILE))
        goodNight.add_action(ScenarioTool.create_wait_action(120))
        goodNight.add_action(ScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))

        goodNight.run(deviceManager)            -> True: everything was accepted
        goodNight.scenarioLastFailures          -> [{"actionUuid": "...", "actionName": "", "deviceUuid": "...", "reason": "deviceNotReachable"}]

    security:
        an action can contain a private value (code of a door...): the scenarios must be saved in an encrypted file
```

**Paramètres de création ajoutés par cette classe**

- `scenarioName: str = ''`
- `scenarioActions: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioName` | oui | name of the scenario, chosen by the user, "" if it is unknown (str) |
| `scenarioActions` | oui | actions of the scenario, in the order of their execution (list(ScenarioAction)) |
| `scenarioActionsCount` | non | number of actions of the scenario (int) |
| `scenarioState` | non | state of the scenario (str: waiting, running, succeeded, failed, stopped) |
| `scenarioExecutionsCount` | non | number of executions started (int) |
| `scenarioLastFailures` | non | failures of the last execution, or of the one in progress (list(dict)) |
| `scenarioIsRunning` | non | allow to know if the scenario is in progress in this program, never saved (bool) |
| `scenarioLastExecutionDatetime` | non | datetime of the start of the last execution, in UTC (datetime (None: never launched)) |
| `scenarioLastExecutionDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime, "" if it is None (str) |
| `strScenarioLastExecutionDatetime` | non | text in the local time of the computer, "" if it is None (str) |

**Méthodes ajoutées par cette classe**

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event: the actions can contain a private value
```

Renvoie : list(str)

#### `get_action`

```python
get_action(actionUuid: str)
```

```text
get an action from its uuid
```

Renvoie : ScenarioAction (None if the action is unknown)

#### `add_action`

```python
add_action(action: ScenarioAction, position: int = None)
```

```text
add an action to the scenario
(position: 0 for the first action, None for the end)
```

Renvoie : bool (False if the class is locked, if the action is not conform or already there, or if the position does not exist)

#### `remove_action`

```python
remove_action(actionUuid: str)
```

```text
remove an action of the scenario
```

Renvoie : bool (False if the class is locked or if the action is unknown)

#### `move_action`

```python
move_action(actionUuid: str, position: int)
```

```text
change the position of an action, 0 for the first one
```

Renvoie : bool (False if the class is locked, if the action is unknown or if the position does not exist)

#### `can_run`

```python
can_run()
```

```text
know if the scenario can be launched now
```

Renvoie : bool (False if it is locked, disabled, expired or already in progress in this program)

#### `run`

```python
run(deviceManager=None, knownScenarios: list = None, stopEvent: Event = None)
```

```text
do all the actions, one after the other, and wait for their end
    - deviceManager: HomeAutomationDeviceManager which receives the orders (None: only useful for a scenario without device)
    - knownScenarios: scenarios which can be launched by a LaunchScenarioAction
    - stopEvent: only given by a LaunchScenarioAction, the two scenarios are then stopped together
(the actions are the ones of the start: a change made during the execution is used the next time)
```

Renvoie : bool (True if everything has succeeded, False if the scenario was not launched, was stopped, or if an action has failed)

#### `execute_actions`

```python
execute_actions(deviceManager=None)
```

```text
method used by run, and by the thread of a ScenarioManager, for do all the actions of a started execution (see start_execution), then note its end
```

Renvoie : bool (True if everything has succeeded)

#### `stop`

```python
stop()
```

```text
stop the execution in progress: the wait ends now, and the next actions are not done
(the orders already sent are not cancelled. A scenario launched by another one stops both)
```

Renvoie : bool (False if the scenario is not in progress)

#### `start_execution`

```python
start_execution(knownScenarios: list = None, stopEvent: Event = None)
```

```text
method used by run for note the start of an execution
(the lock: two threads can not launch the same scenario at the same time)
```

Renvoie : bool (False if the scenario can not be launched)

#### `run_action`

```python
run_action(action: ScenarioAction, deviceManager=None)
```

```text
method used by run for do one action: its failures are added to scenarioLastFailures
(an action which crashes, in a mod, is a failure: only the name of the error is kept, its message can contain a secret)
```

Renvoie : list(dict) (\[\] if the action has succeeded)

#### `end_execution`

```python
end_execution()
```

```text
method used by run for note the end of the execution, the new state depends on the stop and on the failures
```

Renvoie : bool (False if the scenario is not in progress)

#### `get_execution_duration`

```python
get_execution_duration()
```

```text
get the duration of the execution in progress
```

Renvoie : float (in seconds, 0.0 if the scenario is not in progress)

#### `on_action_ended`

```python
on_action_ended(action: ScenarioAction, failures: list)
```

```text
method called after each action: written again for follow the execution (progress on a screen, events...)
(failures: [] if the action has succeeded)
```

Renvoie : None

#### `set_scenario_manager`

```python
set_scenario_manager(scenarioManager=None)
```

```text
method used by a ScenarioManager for follow the executions of the scenario: it creates their events (None: nobody follows them anymore)
```

Renvoie : None

#### `warn_manager`

```python
warn_manager(methodName: str, *values)
```

```text
method used during an execution for call a method of the manager of the scenario, if it has one
(an error of the manager never stops the scenario)
```

Renvoie : bool (True if the manager is warned)

#### `wait`

```python
wait(duration: float)
```

```text
method used by an action for wait, in seconds: the wait ends immediately if the scenario is stopped
```

Renvoie : bool (False if the scenario is stopped)

#### `is_stop_asked`

```python
is_stop_asked()
```

```text
method used by an action for know if the scenario must stop
```

Renvoie : bool

#### `get_stop_event`

```python
get_stop_event()
```

```text
method used by an action for give the same stop to the scenario that it launches
```

Renvoie : threading.Event

#### `get_known_scenarios`

```python
get_known_scenarios()
```

```text
method used by an action for get the scenarios which can be launched, during an execution
```

Renvoie : list(Scenario)

#### `get_known_scenario`

```python
get_known_scenario(scenarioUuid: str)
```

```text
method used by an action for get a scenario which can be launched, from its uuid
```

Renvoie : Scenario (None if it is unknown)

#### `restore_actions`

```python
restore_actions(actionsData: list)
```

```text
build again the actions from their records (given by to_dict), an exception is raised if a record is bad
(the class of a mod which is disabled is replaced by its mother, its informations are kept)
```

Renvoie : bool

#### `restore_execution_informations`

```python
restore_execution_informations(data: dict)
```

```text
restore the informations of the executions from a dict: a loaded scenario still knows its last execution
(a scenario saved during its execution stays "running" in the text, but it can be launched: nothing is in progress in this program)
```

Renvoie : bool (an exception is raised if a data is bad)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## ScenarioAction

Fichier : [`classes/homeAutomation/scenarios/scenarioActions/scenarioAction.py`](../../../classes/homeAutomation/scenarios/scenarioActions/scenarioAction.py) · Hérite de : `MainClass`

```text
class mother of all the actions of the scenarios: one thing to do (turn on a light, wait...)

    the action only knows what to do, its scenario calls execute at the right moment

    daughters, one by kind of action:
        DeviceScenarioAction: gives an order to a device, to a place or to the domicile
        WaitScenarioAction: waits before the next action
        LaunchScenarioAction: launches another scenario

    a daughter only writes execute, all the rest is written here
    a daughter with its own attributes also writes its own to_dict and from_dict, like DeviceScenarioAction

    example of mod, a new action (the text is kept in extraData: no attribute to add):
        class SayScenarioAction(ScenarioAction):
            def execute(self, scenario, deviceManager):
                speaker.say(self.extraData.get("text", ""))
                return []

        scenario.add_action(SayScenarioAction(scenarioActionName="good night", extraData={"text": "good night"}, readOnly=False))
```

**Paramètres de création ajoutés par cette classe**

- `scenarioActionName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenarioActionName` | oui | name of the action, chosen by the user, "" if it is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `create_failure` *(statique)*

```python
create_failure(reason: str, deviceUuid: str = '')
```

```text
method used by execute for describe a failure
    - reason: short text, see the scenario values of globalValues. Never a private value: it is saved and written in the logs
    - deviceUuid: uuid of the device concerned, "" if there is none

    example:
        {"deviceUuid": "...", "reason": "deviceNotReachable"}
```

Renvoie : dict

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(written again by a daughter or a mod which has a private information)
```

Renvoie : list(str)

#### `execute`

```python
execute(scenario, deviceManager)
```

```text
do the action, written by each daughter
    - scenario: Scenario in progress, it gives wait, is_stop_asked and get_known_scenario
    - deviceManager: HomeAutomationDeviceManager which knows the devices (None if the scenario was launched without it)
(the mother does nothing: it takes the place of an action whose mod is disabled, the user must know that it was not done)
```

Renvoie : list(dict) (\[\] if everything has succeeded, see create\_failure)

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

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `execute`, `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `is_ready`, `read_data`, `write_data`, `change_data`, `update`, `to_dict`, `from_dict`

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

#### `sort_devices` *(statique)*

```python
sort_devices(devices: list)
```

```text
sort devices in the order of the alphabet, for show them
(two devices can have the same name: their uuid is then used, the order never changes)
```

Renvoie : list(HomeAutomationDevice) (the values which are not a device are not kept)

## LaunchScenarioAction

Fichier : [`classes/homeAutomation/scenarios/scenarioActions/launchScenarioAction.py`](../../../classes/homeAutomation/scenarios/scenarioActions/launchScenarioAction.py) · Hérite de : `ScenarioAction`

```text
class which describes the launch of another scenario by a scenario

    the next action waits for the end of the launched scenario
    a scenario in progress can not be launched a second time: two scenarios which launch each other do not turn without end

    example:
        action = LaunchScenarioAction(launchScenarioActionScenarioId=goodNight.uuid, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `launchScenarioActionScenarioId: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `launchScenarioActionScenarioId` | oui | uuid of the scenario to launch, "" if it is not chosen (str) |

**Méthodes de ses mères réécrites par cette classe** : `execute`, `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `get_restored_attributes_names`, `set_reachable`, `set_unreachable`, `restore_informations`, `update`, `to_dict`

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

#### `get_place_sensors` *(statique)*

```python
get_place_sensors(placeId: str, devices: list, silenceLimit: float = 0)
```

```text
get the sensors of a place, the parts of the MultiDevice included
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

## ScenarioManager

Fichier : [`classes/homeAutomation/homeAutomationManagers/scenarioManager.py`](../../../classes/homeAutomation/homeAutomationManagers/scenarioManager.py) · Hérite de : `HomeAutomationManager`

```text
class which manages the scenarios of the domicile: list, storage, executions

    a scenario is launched by run_scenario in its own thread: the program continues during this time, and several scenarios can be in progress together
    each execution gives its events: scenario started, each action executed or failed, then scenario executed, failed or stopped
    (a scenario launched by another one, or directly by its method run, gives them too)

    each change of the list or of a scenario is saved immediately, a scenario in progress can not be changed or removed: stop it before
    the result of the executions (state, count, failures) is saved by save_scenario and save_scenarios, and with each other change:
    the memory card of a Raspberry Pi would be used too quickly

    nothing is launched when the scenarios are loaded: a scenario interrupted by the end of the program does not start again

    example:
        class MyManager(ScenarioManager):
            def on_event(self, event):
                if isinstance(event, FailedExecuteScenario):
                    print(event.targetScenarioName, event.extraData["failures"])

        storage = EncryptedElementStorage(storageName="scenarios", storagePath=EncryptedElementStorage.get_storage_path("scenarios", "scenarios.sen"))
        storage.open()

        manager = MyManager(managerName="scenarios", logFilePath="logs/scenarios.log", readOnly=False)
        manager.set_device_manager(deviceManager)
        manager.open(storage)

        manager.add_scenario(goodNight)
        manager.run_scenario(goodNight.uuid)        -> True: it is launched, its end is an event
        manager.stop_scenario(goodNight.uuid)

    security:
        the content of an order (code of a door...) is never in the log, in an event or in an error
        it is in the storage: it must be encrypted
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `scenariosCount` | non | number of scenarios of the manager (int) |
| `runningScenariosCount` | non | number of scenarios in progress (int) |
| `homeAutomationDeviceManager` | non | manager which receives the orders, never saved, see set\_device\_manager (HomeAutomationDeviceManager (None: the orders fail)) |

**Méthodes ajoutées par cette classe**

#### `load_scenarios`

```python
load_scenarios()
```

```text
read the scenarios of the storage, the ones of the manager are replaced
    - a damaged scenario is signaled and not loaded, it stays in the storage
    - nothing is launched
```

Renvoie : bool (False if the scenarios can not be read, or if one is in progress: the ones of the manager do not change)

#### `set_device_manager`

```python
set_device_manager(homeAutomationDeviceManager: HomeAutomationDeviceManager)
```

```text
give the manager which receives the orders of the scenarios (a scenario in progress keeps the previous one)
```

Renvoie : bool (False if the class is locked or if the value is not a manager)

#### `get_scenario`

```python
get_scenario(scenarioUuid: str)
```

```text
get a scenario: it is the instance used by the manager, it shows its state as soon as it changes
(use the methods of the manager for change it: they create the events and save it)
```

Renvoie : Scenario (None if the scenario is unknown)

#### `get_scenarios`

```python
get_scenarios()
```

```text
get all the scenarios, in the order of the alphabet
```

Renvoie : list(Scenario)

#### `get_scenarios_by_name`

```python
get_scenarios_by_name(scenarioName: str)
```

```text
get the scenarios which have a name: small and big letters are the same, and two scenarios can have the same name
```

Renvoie : list(Scenario) (\[\] if there is none)

#### `get_running_scenarios`

```python
get_running_scenarios()
```

```text
get the scenarios in progress, in the order of the alphabet
```

Renvoie : list(Scenario)

#### `get_failures_count`

```python
get_failures_count(scenarioUuid: str)
```

```text
get the number of executions which have failed one after the other, since the start of the program
```

Renvoie : int (0: the last one has succeeded, or the scenario is unknown)

#### `add_scenario`

```python
add_scenario(scenario: Scenario)
```

```text
add a scenario and save it: the manager uses this instance
```

Renvoie : bool (False if the scenario is locked or not conform, if it is already known, or if it can not be saved)

#### `remove_scenario`

```python
remove_scenario(scenarioUuid: str)
```

```text
remove a scenario, from the storage too
(the scenarios which launch it stay: this action will fail, see get_launched_scenarios_ids of ScenarioTool)
```

Renvoie : bool (False if the scenario is unknown or in progress, or if the storage can not be written)

#### `update_scenario`

```python
update_scenario(scenarioUuid: str, updateData: dict)
```

```text
change the informations of a scenario and save them, the scenario does not change if a value is bad

    example:
        manager.update_scenario(goodNight.uuid, {"scenarioName": "good night", "isActive": False})
```

Renvoie : bool (False if the scenario is unknown or in progress, if a value is bad, or if the scenario can not be saved)

#### `save_scenario`

```python
save_scenario(scenarioUuid: str)
```

```text
save a scenario with the result of its last execution
(it is not saved after each execution: the memory card of a Raspberry Pi would be used too quickly)
```

Renvoie : bool

#### `save_scenarios`

```python
save_scenarios()
```

```text
save all the scenarios with the result of their last execution, for example before the end of the program
```

Renvoie : bool (False if at least one scenario is not saved)

#### `add_action`

```python
add_action(scenarioUuid: str, action: ScenarioAction, position: int = None)
```

```text
add an action to a scenario and save it
(position: 0 for the first action, None for the end)
```

Renvoie : bool (False if the scenario is unknown or in progress, if the action or the position is not accepted, or if the scenario can not be saved)

#### `remove_action`

```python
remove_action(scenarioUuid: str, actionUuid: str)
```

```text
remove an action of a scenario and save it
```

Renvoie : bool (False if the scenario or the action is unknown, if the scenario is in progress, or if it can not be saved)

#### `move_action`

```python
move_action(scenarioUuid: str, actionUuid: str, position: int)
```

```text
change the position of an action, 0 for the first one, and save the scenario
```

Renvoie : bool (False if the scenario or the action is unknown, if the scenario is in progress, if the position does not exist, or if the scenario can not be saved)

#### `update_action`

```python
update_action(scenarioUuid: str, actionUuid: str, updateData: dict)
```

```text
change the informations of an action and save its scenario, the action does not change if a value is bad

    example:
        manager.update_action(goodNight.uuid, wait.uuid, {"waitScenarioActionDuration": 60.0})
```

Renvoie : bool (False if the scenario or the action is unknown, if the scenario is in progress, if a value is bad, or if the scenario can not be saved)

#### `run_scenario`

```python
run_scenario(scenarioUuid: str)
```

```text
launch a scenario in its own thread: it does not wait for its end, see on_event and wait_scenario
(the lock of the manager is never used here: a scenario can be launched by the event of a device without block the two managers)
```

Renvoie : bool (False if the scenario is unknown or can not be launched: locked, disabled, expired or already in progress)

#### `stop_scenario`

```python
stop_scenario(scenarioUuid: str)
```

```text
stop a scenario in progress: its wait ends now, its next actions are not done (the orders already sent are not cancelled)
(it does not wait for its end: the event ScenarioStopped is sent when it is really stopped, see wait_scenario)
```

Renvoie : bool (False if the scenario is unknown or not in progress)

#### `stop_scenarios`

```python
stop_scenarios()
```

```text
stop all the scenarios in progress, for example before the end of the program
```

Renvoie : int (number of stopped scenarios)

#### `wait_scenario`

```python
wait_scenario(scenarioUuid: str, timeout: float = None)
```

```text
wait for the end of a scenario launched by run_scenario, and of its events
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (False if the scenario is unknown or still in progress)

#### `wait_scenarios`

```python
wait_scenarios(timeout: float = None)
```

```text
wait for the end of all the scenarios launched by run_scenario
(timeout: maximum duration in seconds for all the scenarios, None for wait without limit)
```

Renvoie : bool (False if at least one scenario is still in progress)

#### `on_scenario_started`

```python
on_scenario_started(scenario: Scenario)
```

```text
method called by a scenario at the start of its execution: it creates its event
```

Renvoie : None

#### `on_action_started`

```python
on_action_started(scenario: Scenario, action: ScenarioAction)
```

```text
method called by a scenario before each of its actions: it creates its event
```

Renvoie : None

#### `on_action_ended`

```python
on_action_ended(scenario: Scenario, action: ScenarioAction, failures: list, duration: float)
```

```text
method called by a scenario after each of its actions: it creates its event
(failures: [] if the action has succeeded, duration: in seconds)
```

Renvoie : None

#### `on_scenario_ended`

```python
on_scenario_ended(scenario: Scenario, state: str, failures: list, duration: float)
```

```text
method called by a scenario at the end of its execution: it creates its event
    - state: succeeded, failed or stopped
    - failures: all the failures of its actions
    - duration: in seconds
```

Renvoie : None

#### `search_scenario`

```python
search_scenario(scenarioUuid: str)
```

```text
method used by the methods which use a scenario: a scenario not found is an event
```

Renvoie : Scenario (None if the manager is locked or if the scenario is unknown)

#### `get_launch_refusal`

```python
get_launch_refusal(scenario: Scenario)
```

```text
method used by run_scenario for explain why a scenario can not be launched
```

Renvoie : str ("" if it can be launched)

#### `apply_change`

```python
apply_change(scenario: Scenario, change, *values)
```

```text
do a change of a scenario then save it: the scenario does not change if something is refused
    - change: method which does the change and returns False if it refuses it, for example scenario.add_action
    - values: values given to this method
```

Renvoie : str (reason of the refusal, "" if the change is done)

#### `save_record`

```python
save_record(scenario: Scenario)
```

```text
write a scenario in the storage, without event
```

Renvoie : bool

#### `emit_scenario_event`

```python
emit_scenario_event(operation: str, scenario: Scenario = None, subEvent: str = '', extraData: dict = None, **values)
```

```text
create an event about a scenario and emit it: it is written in the log and given to on_event
    - scenario: None if the scenario is unknown
    - values: attributes which only exist in this event, for example scenarioDuration
```

Renvoie : bool (False if on\_event failed)

#### `emit_action_event`

```python
emit_action_event(operation: str, scenario: Scenario, action: ScenarioAction = None, subEvent: str = '', extraData: dict = None, **values)
```

```text
create an event about an action of a scenario and emit it: the uuid and the name of the scenario are in its extraData
    - action: None if the action is unknown
    - values: attributes which only exist in this event, for example scenarioActionDuration
```

Renvoie : bool (False if on\_event failed)

#### `get_changes`

```python
get_changes(instance, oldAttributes: dict, updateData: dict)
```

```text
get the old and the new values of the changed informations of a scenario or of an action, for the extraData of an event
(the hidden informations, like the content of an order, are never in it)

    example:
        {"oldValues": {"scenarioName": "night"}, "newValues": {"scenarioName": "good night"}}
```

Renvoie : dict

**Méthodes de ses mères réécrites par cette classe** : `open`, `get_event_classes`, `get_event_text`

## ScenarioTool

Fichier : [`classes/tools/homeAutomationTools/scenarioTool.py`](../../../classes/tools/homeAutomationTools/scenarioTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functinality of a scenario tool

    (it creates the usual actions, it saves and loads the scenarios, and it answers to simple questions about them: it keeps nothing)
    (it launches nothing: see run of Scenario)

    example, the scenario "good night":
        scenario = Scenario(scenarioName="good night", readOnly=False)
        scenario.add_action(ScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId))
        scenario.add_action(ScenarioTool.create_wait_action(120))
        scenario.add_action(ScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE))

        record = ScenarioTool.get_scenario_record(scenario)      # dict to save, or to send
        scenario = ScenarioTool.build_scenario(record)           # the same scenario, with its actions
```

**Méthodes ajoutées par cette classe**

#### `create_device_action` *(statique)*

```python
create_device_action(key: str, content, targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which gives an order to a device, to a place or to the domicile

    example:
        ScenarioTool.create_device_action("open", True, SCENARIO_TARGET_DEVICE, gate.uuid)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_turn_on_action` *(statique)*

```python
create_turn_on_action(targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which turns on a device, or by default the lights of a place or of the domicile

    example:
        ScenarioTool.create_turn_on_action(SCENARIO_TARGET_PLACE, kitchen.placeId)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_turn_off_action` *(statique)*

```python
create_turn_off_action(targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which turns off a device, or by default the lights of a place or of the domicile

    example:
        ScenarioTool.create_turn_off_action(SCENARIO_TARGET_DOMICILE)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_brightness_action` *(statique)*

```python
create_brightness_action(brightness: float, targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which changes the brightness of the lights, in % (0 to 100)

    example:
        ScenarioTool.create_brightness_action(20, SCENARIO_TARGET_PLACE, corridor.placeId)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_color_action` *(statique)*

```python
create_color_action(color: str, targetType: str, targetId: str = '', role: str = 'lighting', actionName: str = '')
```

```text
create the action which changes the color of the lights

    example:
        ScenarioTool.create_color_action("#ff8800", SCENARIO_TARGET_DEVICE, ledStrip.uuid)
```

Renvoie : DeviceScenarioAction (None if a value is not conform)

#### `create_wait_action` *(statique)*

```python
create_wait_action(duration: float, actionName: str = '')
```

```text
create the action which waits before the next one, in seconds

    example:
        ScenarioTool.create_wait_action(120)
```

Renvoie : WaitScenarioAction (None if a value is not conform)

#### `create_launch_action` *(statique)*

```python
create_launch_action(scenarioUuid: str, actionName: str = '')
```

```text
create the action which launches another scenario

    example:
        ScenarioTool.create_launch_action(goodNight.uuid)
```

Renvoie : LaunchScenarioAction (None if a value is not conform)

#### `get_class` *(statique)*

```python
get_class(className: str, motherClass: type)
```

```text
get a class from its name: the mother (ScenarioAction or Scenario), or one of its daughters
(a daughter written by a mod is found as soon as the mod is loaded)
```

Renvoie : class (None if the name is unknown)

#### `get_classes_names` *(statique)*

```python
get_classes_names(instance, motherClass: type)
```

```text
get the name of the class of an instance, then the names of its mothers until motherClass (ScenarioAction or Scenario)
(they are saved with it: if the class of a mod is not found, the first known mother is used)
```

Renvoie : list(str) (\[\] if the instance does not inherit of motherClass)

#### `get_action_record` *(statique)*

```python
get_action_record(action: ScenarioAction, lastRecord: dict = None)
```

```text
get the dict to save for an action: its data and the names of its classes
    - lastRecord: record from which it was built. If its class was unknown (mod disabled), its name and its own informations are kept
    - a content can be private (code of a door...): the record must be saved in an encrypted file
```

Renvoie : dict ({} if it is not conform)

#### `build_action` *(statique)*

```python
build_action(record: dict)
```

```text
build again an action from its record, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother, which does nothing and says it)
```

Renvoie : ScenarioAction (None if the record is damaged)

#### `get_scenario_record` *(statique)*

```python
get_scenario_record(scenario: Scenario, lastRecord: dict = None)
```

```text
get the dict to save for a scenario: its data and the names of its classes
    - lastRecord: record from which it was built. If its class was unknown (mod disabled), its name and its own informations are kept
    - a content can be private (code of a door...): the record must be saved in an encrypted file
```

Renvoie : dict ({} if it is not conform)

#### `build_scenario` *(statique)*

```python
build_scenario(record: dict)
```

```text
build again a scenario from its record, with the first of its classes which is known
(the class of a mod which is disabled, or which fails, is replaced by its mother)
```

Renvoie : Scenario (None if the record is damaged)

#### `get_launched_scenarios_ids` *(statique)*

```python
get_launched_scenarios_ids(scenario: Scenario)
```

```text
get the uuids of the scenarios launched by the actions of a scenario (useful before the removal of a scenario)
```

Renvoie : list(str) (\[\] if there is none)

#### `have_loop` *(statique)*

```python
have_loop(scenario: Scenario, scenarios: list)
```

```text
know if a scenario ends by launching itself, directly or through the other ones
(such a scenario does not turn without end, its second launch is refused: it is only a mistake to show to the user)
```

Renvoie : bool

#### `get_waits_duration` *(statique)*

```python
get_waits_duration(scenario: Scenario, scenarios: list, knownDurations: dict = None)
```

```text
get the total duration of the waits of a scenario and of the scenarios that it launches: it never ends before
(knownDurations: only used by the method itself, for read each scenario only one time)
```

Renvoie : float (in seconds, 0.0 if there is no wait)

#### `sort_scenarios` *(statique)*

```python
sort_scenarios(scenarios: list)
```

```text
sort scenarios in the order of the alphabet, for show them
(two scenarios can have the same name: their uuid is then used, the order never changes)
```

Renvoie : list(Scenario) (the values which are not a scenario are not kept)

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

## WaitScenarioAction

Fichier : [`classes/homeAutomation/scenarios/scenarioActions/waitScenarioAction.py`](../../../classes/homeAutomation/scenarios/scenarioActions/waitScenarioAction.py) · Hérite de : `ScenarioAction`

```text
class which describes a wait between two actions of a scenario

    the wait ends immediately if the scenario is stopped

    example, wait 2 minutes:
        action = WaitScenarioAction(waitScenarioActionDuration=120, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `waitScenarioActionDuration: float = 1.0`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `waitScenarioActionDuration` | oui | duration of the wait, in seconds (float, 1 day maximum) |

**Méthodes de ses mères réécrites par cette classe** : `execute`, `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `get_state_events`, `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`, `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `create_basic_values`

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

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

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

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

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
