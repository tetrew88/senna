# Référence : Les bus

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Bus`](#bus) · [`BusManager`](#busmanager) · [`BusSubscriber`](#bussubscriber) · [`EventBus`](#eventbus) · [`NetworkEventBus`](#networkeventbus)

## Bus

Fichier : [`classes/buses/bus.py`](../../../classes/buses/bus.py) · Hérite de : `MainClass`

```text
class which carries the elements of the core from the classes which publish them to the classes which subscribe to them
    - the two sides do not know each other: a mod can subscribe without changing the class which publishes
    - an element can be any class of the core (a user, a message...), see EventBus for the events and the errors
```

**Paramètres de création ajoutés par cette classe**

- `busName: str = ''`
- `busClassesNames: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `busName` | oui | name of the bus (str) |
| `busClassesNames` | oui | names of the accepted classes, their daughters are accepted too (\[\] for all the classes) (list(str)) |
| `busIsRunning` | non | allow to know if the bus is started, or if a subscriber still works after the stop (bool) |
| `busSubscribersNames` | non | names of the subscribers, in alphabetical order (list(str)) |
| `busSubscribersCount` | non | number of subscribers (int) |
| `busElementsCount` | non | number of elements accepted since the creation of the bus (int) |

**Méthodes ajoutées par cette classe**

#### `get_classes_names` *(statique)*

```python
get_classes_names(classes)
```

```text
get the names of a list of classes, the names are accepted too: they avoid to import the classes

    example:
        Bus.get_classes_names([UserEvent, "ProcessEvent"]) -> ["UserEvent", "ProcessEvent"]
```

Renvoie : list(str) (\[\] if classes is None)

#### `start`

```python
start()
```

```text
start the bus and its subscribers
```

Renvoie : bool (False if the bus is locked, already started, or if a subscriber is still finishing its last work)

#### `stop`

```python
stop(timeout: float = 10)
```

```text
stop the bus: it refuses the new elements, and the subscribers finish the ones which wait
    - timeout: maximum duration in seconds given to all the subscribers, after it the waiting elements are lost
    - a subscriber can call stop: the bus does not wait for it, it ends just after
```

Renvoie : bool (False if the bus is locked, not started, or if a subscriber is still working after the timeout)

#### `publish`

```python
publish(element: MainClass)
```

```text
give an element to the interested subscribers
(it never waits for their work and never raises an exception: it can be called by any on_event)

    example:
        bus.publish(user)
```

Renvoie : bool (True if the bus carries the element, even if nobody wants it)

#### `register_element`

```python
register_element(element: MainClass)
```

```text
method used by publish for count an accepted element
```

Renvoie : bool (False if the element must not be carried)

#### `distribute_element`

```python
distribute_element(element: MainClass)
```

```text
method used by publish for give an element to each subscriber which wants it
```

Renvoie : int (number of interested subscribers)

#### `subscribe`

```python
subscribe(subscriberName: str, handler, classes: list = None, sourcesNames: list = None, maxWaitingElements: int = 1000)
```

```text
call a function for each element of some classes
    - handler: function called with the element, in the thread of the subscriber and never in the one of the program
    - classes: wanted classes or their names, with their daughters (None for all the elements of the bus)
    - sourcesNames: wanted sourceName (None for all the sources)

    example:
        bus.subscribe("lights", print_event, [HomeAutomationDeviceEvent], ["kitchen"])
```

Renvoie : bool (False if the bus is locked, if the name is already used, or if a value is not conform)

#### `unsubscribe`

```python
unsubscribe(subscriberName: str, timeout: float = 10)
```

```text
remove a subscriber: the elements which wait for it are lost
(timeout: maximum duration in seconds of the wait of its work in progress. It is removed even if it is longer)
```

Renvoie : bool (False if the bus is locked or if the name is unknown)

#### `add_subscriber`

```python
add_subscriber(subscriber: BusSubscriber)
```

```text
add a BusSubscriber or one of its daughters, it is started if the bus is started
(a subscriber belongs to only one bus)
```

Renvoie : bool (False if the bus or the subscriber is locked, if its name is empty or already used, or if it already works)

#### `get_subscriber`

```python
get_subscriber(subscriberName: str)
```

```text
get a subscriber from its name
```

Renvoie : BusSubscriber (None if the name is unknown)

#### `get_subscribers`

```python
get_subscribers()
```

```text
get all the subscribers
```

Renvoie : list(BusSubscriber) (in the alphabetical order of their names)

#### `is_element_accepted`

```python
is_element_accepted(element: MainClass)
```

```text
know if the bus carries an element: by default, from busClassesNames
```

Renvoie : bool

#### `create_subscriber`

```python
create_subscriber(subscriberName: str, classesNames: list, sourcesNames: list, maxWaitingElements: int)
```

```text
method used by subscribe for create the subscriber: written again for use a daughter of BusSubscriber
```

Renvoie : BusSubscriber (not locked)

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event of the bus itself (started, subscriber failed...), not for the elements that it carries
    - it can be called by several threads at the same time
    - an event created by the work of on_event is not given to on_event: they would follow each other without end

    example:
        class MyBus(EventBus):
            def on_event(self, event):
                print(event.event, event.subEvent)
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the bus: written again by a bus which has its own events
(imported here and not at the beginning of the file: these events import the class Bus)
```

Renvoie : dict ({name of the operation: class of the event})

#### `set_event_receiver`

```python
set_event_receiver(receiver)
```

```text
method used by the BusManager for receive the events of the bus too, after on_event
(receiver: function called with the event, None for remove it)
```

Renvoie : bool (False if it is not a function)

#### `emit_event`

```python
emit_event(event: Event)
```

```text
give an event to on_event, then to the manager of the bus
    - an error in the on_event of a mod never stops the bus
    - an event created by the work of on_event is not given: on_event would call itself without end
```

Renvoie : bool (False if on\_event is not called or failed)

#### `emit_bus_event`

```python
emit_bus_event(operation: str, subEvent: str = '', subscriberName: str = '')
```

```text
create an event about the bus and emit it
    - operation: key of get_event_classes, example: "started"
    - subscriberName: name of the subscriber, "" if no subscriber is concerned
```

Renvoie : bool

#### `report_element`

```python
report_element(operation: str, subscriber: BusSubscriber, element: MainClass, reason: str = '')
```

```text
method called for tell what happened to an element: only the problems give an event
(operation: "handled", "failed", "lost", "filtered", "failedFilter" or "ignored". subscriber: None if nobody is concerned)
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## BusManager

Fichier : [`classes/buses/busManager.py`](../../../classes/buses/busManager.py) · Hérite de : `MainClass`

```text
class which holds all the buses of a program: an element published one time goes on each bus which accepts it
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `busesNames` | non | names of the buses, in alphabetical order (list(str)) |
| `busesCount` | non | number of buses (int) |

**Méthodes ajoutées par cette classe**

#### `create_core_manager`

```python
create_core_manager()
```

```text
create a manager with the usual buses of a program: events, errors, users, devices...
(see CORE_BUSES_CLASSES. A bus without subscriber costs almost nothing: no thread is started for it)
```

Renvoie : BusManager (not locked and not started)

#### `add_bus`

```python
add_bus(bus: Bus)
```

```text
add a bus: one of the core or one of a mod, started or not
(its name must not change after: the manager knows it under this name)
```

Renvoie : bool (False if the manager is locked, if it is not a bus, or if its name is empty or already used)

#### `remove_bus`

```python
remove_bus(busName: str, timeout: float = 10)
```

```text
stop a bus and remove it
(timeout: maximum duration in seconds given to its subscribers. It is removed even if they are longer)
```

Renvoie : bool (False if the manager is locked or if the name is unknown)

#### `get_bus`

```python
get_bus(busName: str)
```

```text
get a bus from its name
```

Renvoie : Bus (None if the name is unknown)

#### `get_buses`

```python
get_buses()
```

```text
get all the buses
```

Renvoie : list(Bus) (in the alphabetical order of their names)

#### `start`

```python
start()
```

```text
start all the buses which are not started
(a bus which can not start does not stop the other ones)
```

Renvoie : bool (True if all the buses are started)

#### `stop`

```python
stop(timeout: float = 10)
```

```text
stop all the started buses, one after the other
(timeout: maximum duration in seconds given to each bus for finish its waiting elements)
```

Renvoie : bool (True if all the buses are stopped)

#### `publish`

```python
publish(element: MainClass)
```

```text
give an element to each bus which accepts it
(it never waits for the subscribers and never raises an exception: it can be called by any on_event)

    example:
        busManager.publish(UserLoggedIn()) -> ["events", "users"]
```

Renvoie : list(str) (names of the buses which carry the element)

#### `subscribe`

```python
subscribe(busName: str, subscriberName: str, handler, classes: list = None, sourcesNames: list = None, maxWaitingElements: int = 1000)
```

```text
call a function for each element of a bus, see subscribe of Bus

    example:
        busManager.subscribe(DEVICE_BUS, "lights", print_event, ["HomeAutomationDeviceOperationEvent"])
```

Renvoie : bool (False if the bus is unknown, or if it refuses the subscriber)

#### `unsubscribe`

```python
unsubscribe(busName: str, subscriberName: str, timeout: float = 10)
```

```text
remove a subscriber of a bus, see unsubscribe of Bus
```

Renvoie : bool (False if the bus or the subscriber is unknown)

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event of the manager and of its buses: only one place to follow for all the buses
    - it can be called by several threads at the same time
    - an event created by the work of on_event is not given to on_event: they would follow each other without end

    example:
        class MyBusManager(BusManager):
            def on_event(self, event):
                if isinstance(event, EventHandlerFailed):
                    print(event.handlerName, "failed:", event.routingReason)
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the manager: written again by a manager which has its own events
```

Renvoie : dict ({name of the operation: class of the event})

#### `emit_event`

```python
emit_event(event: Event)
```

```text
give an event to on_event, the buses of the manager call it for their own events
    - an error in the on_event of a mod never stops the manager or the buses
    - an event created by the work of on_event is not given: on_event would call itself without end
```

Renvoie : bool (False if on\_event is not called or failed)

#### `emit_manager_event`

```python
emit_manager_event(operation: str, bus: Bus = None, subEvent: str = '', subscriberName: str = '')
```

```text
create an event about a bus of the manager and emit it
    - operation: key of get_event_classes, example: "registered"
    - bus: None if the bus is not known
```

Renvoie : bool

## BusSubscriber

Fichier : [`classes/buses/busSubscriber.py`](../../../classes/buses/busSubscriber.py) · Hérite de : `MainClass`

```text
class which receives the elements of a bus: it chooses the ones it wants, and it treats them one after the other
    - each subscriber works in its own thread: a slow or broken subscriber never delays the bus or the other subscribers
    - the elements with the highest priority are treated first, the other ones in the order of their arrival
```

**Paramètres de création ajoutés par cette classe**

- `busSubscriberName: str = ''`
- `busSubscriberClassesNames: list = None`
- `busSubscriberSourcesNames: list = None`
- `busSubscriberMaxWaitingElements: int = 1000`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `busSubscriberName` | oui | name of the subscriber, unique in its bus (str) |
| `busSubscriberClassesNames` | oui | names of the wanted classes, their daughters are wanted too (\[\] for all the classes) (list(str)) |
| `busSubscriberSourcesNames` | oui | wanted sourceName of the elements (\[\] for all the sources) (list(str)) |
| `busSubscriberMaxWaitingElements` | oui | maximum number of elements which wait, over it the new ones are lost (int) |
| `busSubscriberHandler` | oui | function called by on\_element for each element (function (None if there is no function)) (readonly, see set\_handler) |
| `busSubscriberIsRunning` | non | allow to know if the subscriber can receive elements or still works (bool) |
| `busSubscriberIsOverloaded` | non | allow to know if elements are lost because too many of them wait (bool) |
| `busSubscriberWaitingCount` | non | number of elements which wait (int) |
| `busSubscriberHandledCount` | non | number of elements treated without problem (int) |
| `busSubscriberFailedCount` | non | number of elements whose treatment failed (int) |
| `busSubscriberLostCount` | non | number of elements lost: too many waiting elements, or end of the subscriber (int) |
| `busSubscriberLastFailure` | non | name of the class of the last exception (str ("" if there is none)) |

**Méthodes ajoutées par cette classe**

#### `have_class` *(statique)*

```python
have_class(element, classesNames: list)
```

```text
know if an element is of one of the classes of a list, or of one of their daughters
(names and not classes: a program can name the class of a mod or of the home automation without importing it)

    example:
        BusSubscriber.have_class(ProcessCrashed(), ["ProcessEvent"]) -> True
```

Renvoie : bool

#### `is_element_wanted`

```python
is_element_wanted(element: MainClass)
```

```text
know if the subscriber wants an element: by default, from its class and its sourceName
(called by the program which publishes: it must be fast)

    example:
        class HotSubscriber(BusSubscriber):
            def is_element_wanted(self, element):
                return BusSubscriber.is_element_wanted(self, element) and element.eventLevel >= 2
```

Renvoie : bool

#### `on_element`

```python
on_element(element: MainClass)
```

```text
method called for each element, in the thread of the subscriber: by default, it calls the function given to set_handler
(all the subscribers receive the same element, not a copy: read it, do not change it)
```

Renvoie : None

#### `set_handler`

```python
set_handler(handler)
```

```text
choose the function called for each element, it receives the element
```

Renvoie : bool (False if the class is locked or if it is not a function)

#### `start`

```python
start(reportFunction=None)
```

```text
start the thread of the subscriber
(reportFunction: function of the bus, called with (operation, subscriber, element, reason) when an element is handled, failed or lost)
```

Renvoie : bool (False if the class is locked, or if its last work is not finished)

#### `receive_element`

```python
receive_element(element: MainClass)
```

```text
add an element to the waiting ones: the program which publishes never waits for the work of the subscriber
(the beginning of an overload is reported only one time, then the lost elements are only counted)
```

Renvoie : bool (False if the element is lost)

#### `request_stop`

```python
request_stop()
```

```text
ask the end of the subscriber without waiting for it: it finishes its waiting elements, and it refuses the new ones
```

Renvoie : None

#### `stop`

```python
stop(timeout: float = 10, finishElements: bool = True)
```

```text
stop the subscriber
    - timeout: maximum duration in seconds given to it for finish, after it the waiting elements are lost
    - finishElements: False for lose the waiting elements immediately
    - called by on_element itself: the subscriber can not wait for its own end, it ends just after
```

Renvoie : bool (False if on\_element is still working after the timeout: the subscriber ends when it finishes)

#### `forget_elements`

```python
forget_elements()
```

```text
lose all the waiting elements
```

Renvoie : int (number of lost elements)

#### `work`

```python
work()
```

```text
treat the elements one after the other until the end of the subscriber
```

Renvoie : None

#### `wait_element`

```python
wait_element()
```

```text
wait for the next element: the thread sleeps during this time, it does not use the processor
```

Renvoie : MainClass (None at the end of the subscriber)

#### `treat_element`

```python
treat_element(element: MainClass)
```

```text
give an element to on_element: an error is counted and reported, it never stops the subscriber
```

Renvoie : bool

#### `report`

```python
report(operation: str, element: MainClass, reason: str = '')
```

```text
tell to the bus what happened to an element
(operation: "handled", "failed" or "lost")
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## EventBus

Fichier : [`classes/buses/eventBus.py`](../../../classes/buses/eventBus.py) · Hérite de : `Bus`

```text
bus of the events and of the errors: a class publishes its events one time, all the interested classes receive them
```

**Paramètres de création ajoutés par cette classe**

- `eventBusIsTraced: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `eventBusIsTraced` | oui | True for give to on\_event the way of each event, useful for find a problem but slow (bool) |

**Méthodes ajoutées par cette classe**

#### `is_event_received`

```python
is_event_received(event: Event)
```

```text
know if an event was already received
```

Renvoie : bool

#### `emit_routing_event`

```python
emit_routing_event(operation: str, event: Event, subscriberName: str = '', reason: str = '')
```

```text
create an event about the way of an event in the bus and emit it
(operation: key of get_event_classes, example: "handled")
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `register_element`, `distribute_element`, `is_element_accepted`, `get_event_classes`, `report_element`, `update`, `to_dict`, `from_dict`

## NetworkEventBus

Fichier : [`classes/buses/networkEventBus.py`](../../../classes/buses/networkEventBus.py) · Hérite de : `EventBus`

```text
event bus shared by several computers: an event published on a Raspberry Pi arrives on the bus of the other ones
    - everything goes through the central computer: a client only talks to the server, which gives the event to the other clients
    - only the classes of networkBusSharedClassesNames travel, in the two directions: by default, nothing
```

**Paramètres de création ajoutés par cette classe**

- `networkBusSharedClassesNames: list = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `networkBusSharedClassesNames` | oui | names of the classes sent to the other computers and accepted from them, with their daughters (\[\] for nothing) (list(str)) |
| `networkBusIsConnected` | non | allow to know if the bus uses a NetworkServer or a NetworkClient (bool) |

**Méthodes ajoutées par cette classe**

#### `connect`

```python
connect(networkLink)
```

```text
give the NetworkServer (central computer) or the NetworkClient (other computers) to the bus
(the program starts and stops it itself. The events are sent by a subscriber of the bus: a slow network never delays the program)
```

Renvoie : bool (False if the bus is locked, already connected, or if it is not a server or a client)

#### `disconnect`

```python
disconnect()
```

```text
stop to share the events: the server or the client is not stopped
```

Renvoie : bool (False if the bus is locked or not connected)

#### `receive_message`

```python
receive_message(message: Message)
```

```text
publish the event of a message: one line in the on_message of the server or of the client
(the server and the client have already checked the signature of the message)
```

Renvoie : bool (False if it is not an event, if it is not shared, or if it was already received)

#### `get_network_registry`

```python
get_network_registry(networkLink)
```

```text
method used by receive_message for get the registry of the server or of the client
```

Renvoie : ClassRegistry (None if it was never started)

#### `send_network_event`

```python
send_network_event(event: Event)
```

```text
method called for each event of the bus, in the thread of its subscriber: it sends the shared ones
    - on the central computer: to all the clients, except the one which sent the event
    - on another computer: to the server, except if the event comes from it
```

Renvoie : list(str) (names of the computers to which the event is sent)

#### `is_event_shared`

```python
is_event_shared(event: Event)
```

```text
know if an event can travel between the computers, in the two directions
(written again by a mod which wants another choice: keep the refused classes, each sending would start another one without end)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`
