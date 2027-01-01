# Référence : Réseau

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Host`](#host) · [`HostPairing`](#hostpairing) · [`HostPairingConsole`](#hostpairingconsole) · [`Message`](#message) · [`NetworkClient`](#networkclient) · [`NetworkServer`](#networkserver) · [`ServerClient`](#serverclient) · [`ExternalHost`](#externalhost) · [`HostPairingReceiver`](#hostpairingreceiver) · [`HostPairingSender`](#hostpairingsender) · [`NetworkTool`](#networktool) · [`SennaHost`](#sennahost) · [`HostPairingTool`](#hostpairingtool) · [`NetworkDiscoveryTool`](#networkdiscoverytool)

## Host

Fichier : [`classes/networks/hosts/host.py`](../../../classes/networks/hosts/host.py) · Hérite de : `MainClass`

```text
class which keeps the informations of a computer watched by a network monitor:
the NetworkMonitor creates one for each computer given to add_host, and updates it at each check

    (a computer does not need senna: an internet box, a NAS, a printer or a web site can be watched)

    difference with ServerClient:
        ServerClient: program which uses senna and connects itself to the server
        Host: any computer, senna goes to see if it answers

    daughters, created by NetworkDiscoveryTool when it finds the computers of the network:
        SennaHost: a program which uses senna
        ExternalHost: another computer (internet box, television, phone...)

    example:
        host = monitor.get_host("nas")

        if host is not None and host.hostState == HOST_UNREACHABLE:
            print(host.hostLastResponseDatetime)
```

**Paramètres de création ajoutés par cette classe**

- `hostName: str = ''`
- `hostAddress: str = ''`
- `hostPort: int = -1`
- `hostState: str = 'unknown'`
- `hostConnectionState: str = ''`
- `hostResponseTime: float = -1.0`
- `hostLastResponseDatetime: datetime.datetime = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `hostName` | oui | name chosen for the computer, "" if it is unknown (str) |
| `hostAddress` | oui | name or ip address of the computer on the network, "" if it is unknown, it is never written in an event (str) |
| `hostPort` | oui | port of the program which must answer (int (UNKNOWN\_NETWORK\_PORT: unknown)) |
| `hostState` | oui | state of the computer, decided by the network monitor (str (HOST\_UNKNOWN, HOST\_REACHABLE, HOST\_SLOW, HOST\_UNREACHABLE)) |
| `hostConnectionState` | oui | result of the last check, see get\_host\_state of NetworkTool (str ("": never checked)) |
| `hostResponseTime` | oui | response time of the last check, in seconds (float (UNKNOWN\_RESPONSE\_TIME: unknown)) |
| `hostLastResponseDatetime` | oui | datetime of the last answer of the computer, in UTC (datetime (None: it never answered)) |
| `hostLastResponseDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str ("": it never answered)) |

**Méthodes ajoutées par cette classe**

#### `convert_host_datetime` *(statique)*

```python
convert_host_datetime(value: datetime)
```

```text
convert a datetime of the host in UTC, a datetime without timezone is in the local time of the computer
```

Renvoie : datetime (None if the datetime is unknown)

#### `get_hidden_attributes_names` *(statique)*

```python
get_hidden_attributes_names()
```

```text
get the names of the attributes which are never written in an event
(HostDiffChecked replaces their values. Written again by a daughter or a mod which has other private informations)
```

Renvoie : list(str)

#### `set_response`

```python
set_response(connectionState: str, responseTime: float = -0)
```

```text
note that the computer has answered, now
    - connectionState: result of the check ("connected", or "refused" if the computer is on but its program does not listen)
    - responseTime: in seconds, UNKNOWN_RESPONSE_TIME if it is unknown
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `set_no_response`

```python
set_no_response(connectionState: str)
```

```text
note that the computer has not answered: the datetime of its last answer is kept
(connectionState: result of the check, "timeout", "unreachable" or "unknownHost")
```

Renvoie : bool (False if the class is locked or if a value is not conform)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## HostPairing

Fichier : [`classes/networks/hostPairings/hostPairing.py`](../../../classes/networks/hostPairings/hostPairing.py) · Hérite de : `MainClass`

```text
class contained all basic information/functionality of a host pairing: the sending of the secret key to a new computer

    two daughters, one for each computer:
        HostPairingReceiver: on the new computer. It shows a code, then it waits for the secret key
        HostPairingSender: on the central computer. It finds the new computers, and it sends the secret key to the one which has the good code

    steps of a pairing:
        1. the two computers exchange public keys, and create a key from them and from the code
        2. the central computer proves that it knows the code, then the new computer does it too
        3. only then, the central computer sends the secret key, encrypted
        4. the new computer saves it and confirms it with its fingerprint
```

**Paramètres de création ajoutés par cette classe**

- `hostPairingName: str = ''`
- `hostPairingPort: int = 25052`
- `secretKeyFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `hostPairingName` | oui | name of this computer, shown on the other one (str) |
| `hostPairingPort` | oui | port on which the new computer waits (int) |
| `secretKeyFilePath` | oui | path of the secret key file of this computer, "" for the usual place, see SecretKeyTool (str) |
| `hostPairingIsRunning` | non | allow to know if a pairing is waiting or in progress (bool) |
| `hostPairingRefusedCodesCount` | non | number of bad codes since the beginning of the pairing (int) |
| `hostPairingFailure` | non | reason of the last failure, see the HOST\_PAIRING values (str ("" if there is no failure)) |
| `pairedHostName` | non | name of the other computer, when the pairing has succeeded (str ("" before)) |

**Méthodes ajoutées par cette classe**

#### `get_used_secret_key_file_path`

```python
get_used_secret_key_file_path()
```

```text
get the path of the secret key file: secretKeyFilePath, or the usual place if it is ""
```

Renvoie : str ("" if the home folder is unknown)

#### `get_secret_key_fingerprint`

```python
get_secret_key_fingerprint()
```

```text
get the fingerprint of the secret key of this computer: the two computers must show the same one after the pairing
```

Renvoie : str ("" if there is no conform secret key)

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event of the pairing: by default it does nothing

    example:
        class MyReceiver(HostPairingReceiver):
            def on_event(self, event):
                print(event.event)
```

Renvoie : None

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the pairing: written again by a daughter which has its own events
(imported here and not at the beginning of the file: these events import the class HostPairing)
```

Renvoie : dict ({name of the operation: class of the event})

#### `emit_event`

```python
emit_event(event: Event)
```

```text
give an event to on_event
    - an error in the on_event of a mod never stops the pairing
    - an event created by the work of on_event is not given: on_event would call itself without end
```

Renvoie : bool (False if on\_event is not called or failed)

#### `emit_host_pairing_event`

```python
emit_host_pairing_event(operation: str, subEvent: str = '', hostName: str = '')
```

```text
create an event about the pairing and emit it
    - operation: key of get_event_classes, example: "started"
    - hostName: name of the other computer, "" if it is not known
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## HostPairingConsole

Fichier : [`classes/networks/hostPairings/hostPairingConsole.py`](../../../classes/networks/hostPairings/hostPairingConsole.py) · Hérite de : `MainClass`

```text
class which adds a new computer to senna in a terminal: the secret key is sent to it, nothing is copied by hand

    used by pairingLauncher.py

        python pairingLauncher.py wait    on the new Raspberry Pi: shows a code and waits
        python pairingLauncher.py add     on the central computer: finds the Raspberry Pi and asks its code

    the code is asked by the program, it is never written in the command: the commands stay in the history of the terminal
```

**Méthodes ajoutées par cette classe**

#### `run`

```python
run(arguments: list, secretKeyFilePath: str = '')
```

```text
method used by pairingLauncher.py for execute a command
(secretKeyFilePath: "" for the usual place)
```

Renvoie : int (exit code of the program, 0: success)

#### `wait_secret_key`

```python
wait_secret_key(receiver: HostPairingReceiver)
```

```text
method used on the new computer for show the code and wait for the secret key
```

Renvoie : bool

#### `add_host`

```python
add_host(sender: HostPairingSender)
```

```text
method used on the central computer for send the secret key to a new computer
```

Renvoie : bool

#### `prepare_secret_key`

```python
prepare_secret_key(sender: HostPairingSender)
```

```text
method used by add_host for check the secret key of the central computer, or create the first one if the user accepts
```

Renvoie : bool (True if there is a secret key to send)

#### `choose_host`

```python
choose_host(sender: HostPairingSender)
```

```text
method used by add_host for choose the new computer: the only one found, or the one chosen in the list
(if nothing is found, the user can type the address shown by the new computer)
```

Renvoie : dict ({"name": str, "address": str, "port": int (None: usual port)}, None if the user stops)

#### `try_codes`

```python
try_codes(sender: HostPairingSender, host: dict)
```

```text
method used by add_host for ask the code and send the secret key: the user has a few tries
(only a bad code is asked again: another failure would come back)
```

Renvoie : bool

#### `get_computer_name`

```python
get_computer_name()
```

```text
get the name of this computer, shown on the other one
```

Renvoie : str ("senna" if the name of the computer can not be used)

#### `ask`

```python
ask(name: str, *values)
```

```text
ask a text to the user
```

Renvoie : str

#### `write`

```python
write(name: str, *values)
```

```text
write a text in the terminal
```

Renvoie : None

#### `write_failure`

```python
write_failure(failure: str)
```

```text
explain a failure to the user
(failure: see the HOST_PAIRING values)
```

Renvoie : None

## Message

Fichier : [`classes/messages/message.py`](../../../classes/messages/message.py) · Hérite de : `MainClass`

```text
class which contains what a program sends to another program: an event, an error, or a request

    life of a message:
        the sender creates the message, puts a content in it, signs it, then sends it (to_bytes)
        the recipient builds it again (__init_from_bytes__), checks its signature and its age, then reads its content

    the signature proves that the message comes from a program which knows the secret key, and that nothing was changed:
        a signed message is locked, like a closed envelope
        to change it: unlock it, modify it, then sign it again

    the signature does not hide the content: NetworkServer and NetworkClient encrypt the whole message when they send it
    (a message written in a file, or sent without them, can be read by anybody)
```

**Paramètres de création ajoutés par cette classe**

- `messageSender: str = ''`
- `messageRecipient: str = ''`
- `messageSubject: str = ''`
- `messageContentName: str = ''`
- `messageContent: dict = None`
- `messageDatetime: datetime.datetime = None`
- `messageSignature: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `messageSender` | oui | name of the program which sends the message (str) |
| `messageRecipient` | oui | name of the program which must receive the message (str) |
| `messageSubject` | oui | short text which says what the message is, example: "getTemperature" (str) |
| `messageContentName` | oui | name in the registry of the class of the content (str ("" if the content is a simple dict)) |
| `messageContent` | oui | content of the message, an instance is kept as its dict (dict) |
| `messageDatetime` | non | datetime of the creation of the message, then of its signature, in UTC (datetime) |
| `strMessageDatetime` | non | text in the local time of the computer (str) |
| `messageDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str) |
| `messageSignature` | non | signature written by sign (str ("" if the message is not signed)) |
| `messageIsSigned` | non | allow to know if the message has a signature, use check\_signature for know if it is good (bool) |

**Méthodes ajoutées par cette classe**

#### `create_secret_key` *(statique)*

```python
create_secret_key()
```

```text
create a new secret key: the same key must be copied in all the programs which talk together
(keep it in a protected file, see SecretKeyFile, never in the code, in a log or in an event)
```

Renvoie : str (64 characters)

#### `set_content_from_instance`

```python
set_content_from_instance(instance: MainClass, registry: ClassRegistry)
```

```text
put an instance of the core or of a mod in the message: an event, an error...
(the registry gives the name of its class, the recipient gives this name to its own registry)

    example:
        message.set_content_from_instance(RamAlmostFull(), registry)
```

Renvoie : bool (False if the message is locked, if the instance is not conform, or if its class is not in the registry)

#### `create_content_instance`

```python
create_content_instance(registry: ClassRegistry, awaitedClass: type = <class 'MainClass'>)
```

```text
build again the instance put in the message by set_content_from_instance
(check the signature before: the content of an unknown sender must not be used)
(awaitedClass: any other class is refused, example: Event for accept only the events and the errors)

    example:
        message.create_content_instance(registry, Event) -> the same RamAlmostFull
```

Renvoie : class instance (None if the content is a simple dict, or if the registry refuses it)

#### `sign`

```python
sign(secretKey: str)
```

```text
sign the message, to call just before sending it:
    - the message takes the current datetime
    - it is locked
    - its signature is written
```

Renvoie : bool (False if the message is locked, not conform, or if the secret key is not conform)

#### `check_signature`

```python
check_signature(secretKey: str)
```

```text
check that the message was signed with the same secret key, and that nothing was changed since
(a good message can be sent again by somebody else: check also is_recent, and refuse a uuid already received)
```

Renvoie : bool

#### `is_recent`

```python
is_recent(maxAge: float = 0)
```

```text
check that the message was signed a short time ago
(maxAge: maximum difference in seconds between the hour of the message and the hour of this computer)
```

Renvoie : bool

#### `compute_signature`

```python
compute_signature(secretKey: str)
```

```text
get the signature that the message must have with this secret key
(all the data of the message are signed, except the signature, the checksum, and the datetimes in the local time of the computer)
```

Renvoie : str ("" if the message or the secret key is not conform)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## NetworkClient

Fichier : [`classes/networks/networkClient.py`](../../../classes/networks/networkClient.py) · Hérite de : `MainClass`

```text
class which connects a program to a network server, sends it messages and events, and receives its own ones:
it works in the background, the program which starts it continues during this time

    life of the connection:
        the client connects to the server, then it sends a first message which gives its name
        the server answers: the client is connected, each side can send a message at any time
        if the server does not answer or if the connection is lost, the client tries again by itself until its stop:
            it waits 1 second before the first new try, then 2, 4, 8... up to 30 seconds

    address of the server:
        it can stay empty (networkClientServerAddress=""): the client then finds the server by itself on the local network, from its name
        (the server must be visible from the network: see NetworkServer. Its port is found too, networkClientServerPort is not used)
        the client also announces itself on the network, except if its server is on its own computer

    a received message is refused if:
        it is not encrypted and signed with the secret key of the client
        it is made for another program, or it does not come from the awaited server
        it is too old, or it was signed before the start of the client
        it was already received

    example:
        class KitchenClient(NetworkClient):
            def on_message(self, message):
                event = message.create_content_instance(self.networkClientRegistry, Event)

                if event is not None:
                    print(event.event)

        client = KitchenClient(networkClientName="kitchen", networkClientServerName="homeAutomationSystem", networkClientServerAddress="192.168.1.10", readOnly=False)
        client.start(secretKey)

        if client.wait_connection(10):
            client.send_message(Message(messageSubject="getTemperature"))
```

**Paramètres de création ajoutés par cette classe**

- `networkClientName: str = ''`
- `networkClientServerName: str = ''`
- `networkClientServerAddress: str = '127.0.0.1'`
- `networkClientServerPort: int = 25050`
- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `networkClientName` | oui | name of the client on the network, each client of a server has its own name (str) |
| `networkClientServerName` | oui | name of the server: a message which comes from another program is refused (str) |
| `networkClientServerAddress` | oui | ip address of the server, or name of its computer (str ("127.0.0.1": the server is on this computer, "": the client finds it by itself)) |
| `networkClientServerPort` | oui | port listened by the server (int) |
| `logFilePath` | oui | path of the log where the events are written, "" for write nothing (str) |
| `networkClientIsRunning` | non | allow to know if the client works in the background, connected or not (bool) |
| `networkClientIsConnected` | non | allow to know if the server has accepted the client, and if the connection is still open (bool) |
| `networkClientRegistry` | non | registry given to start, it allows to build again the received events (ClassRegistry (None: the client was never started)) |

**Méthodes ajoutées par cette classe**

#### `start`

```python
start(secretKey: str, registry: ClassRegistry = None)
```

```text
start the client in the background: it connects to the server by itself, and again after each cut
    - secretKey: key shared by all the programs, see Message.create_secret_key. It is never saved with the client
    - registry: registry which knows the classes of the mods, None for only use the classes of the core
(True does not mean that the client is already connected: the server can be off, use wait_connection for wait for it)
```

Renvoie : bool (False if the client is locked, already started, or if it can not start: the reason is in the event)

#### `stop`

```python
stop(timeout: float = 15)
```

```text
stop the client: the connection is closed, the on_message in progress is finished before
(timeout: maximum duration in seconds given to the work in progress)
```

Renvoie : bool (True if the client is stopped, False if it is locked, not started, or if the work in progress is too long)

#### `wait`

```python
wait(timeout: float = None)
```

```text
wait for the end of the client: the program does nothing else during this time
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (True if the client is stopped)

#### `wait_connection`

```python
wait_connection(timeout: float = None)
```

```text
wait until the server accepts the client: the program does nothing else during this time
    - timeout: maximum duration in seconds, None for wait without limit
    - on_message and on_event can not wait: the client connects after them, the answer is given immediately
```

Renvoie : bool (True if the client is connected)

#### `join_thread`

```python
join_thread(duration: float)
```

```text
method used by stop and wait for wait for the end of the work in progress
(duration: maximum duration in seconds)
```

Renvoie : None

#### `send_message`

```python
send_message(message: Message)
```

```text
send a message to the server
    - the client sends a copy: it writes the sender, the recipient and the signature on it, the message given does not change
    - True does not mean that the server has read the message: it must answer for confirm it
    - if the client is not connected, the message is not kept: the program chooses if it must be sent again later
    - a server which does not answer anymore can block the method during a few seconds

    example:
        client.send_message(Message(messageSubject="temperature", messageContent={"value": 20.5}))
```

Renvoie : bool (True if the message is sent)

#### `send_event`

```python
send_event(event: Event)
```

```text
send an event or an error to the server
(the server builds it again with message.create_content_instance(registry, Event), the event of a mod must be in the two registries)

    example:
        client.send_event(Event(event="door opened"))
```

Renvoie : bool (True if the event is sent)

#### `create_event_message`

```python
create_event_message(event: Event)
```

```text
method used by send_event for put an event in a message
```

Renvoie : Message (None if the client was never started, if the event is not conform, or if its class is not in the registry)

#### `transmit_message`

```python
transmit_message(server: dict, message: Message)
```

```text
sign a copy of a message and send it on a connection
    - message: copy sent, None if the message given is not conform
    - failure: reason of the failure, "" if the message is sent
```

Renvoie : dict ({"message": Message, "failure": str})

#### `on_message`

```python
on_message(message: Message)
```

```text
method called for each accepted message: written again for react to them (an answer, a routine, an event of the server...)
    - an event sent by the server arrives here: its messageSubject is NETWORK_EVENT_SUBJECT, create_content_instance builds it again
    - the messages are given one after the other: a long work delays the next ones

    example:
        class MyClient(NetworkClient):
            def on_message(self, message):
                event = message.create_content_instance(self.networkClientRegistry, Event)

                if event is not None and event.subEvent == "good night":
                    self.send_message(Message(messageSubject="lightsOff"))
```

Renvoie : None

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error of the client: written again for react to them (the connection is lost, a message is refused...)
    - the events sent by the server are not given here, but to on_message
    - an event created by the work of on_event is not given to on_event: they would follow each other without end

    example:
        class MyClient(NetworkClient):
            def on_event(self, event):
                if isinstance(event, NetworkClientConnected):
                    self.send_message(Message(messageSubject="getTemperature"))
```

Renvoie : None

#### `is_announced`

```python
is_announced()
```

```text
know if the client must be announced on the network
(written again by a mod which wants a discreet client)
```

Renvoie : bool (False if the server is on the computer of the client: they do not use the network)

#### `is_event_logged`

```python
is_event_logged(event: Event)
```

```text
know if an event must be written in the log
(the messages sent and received without problem are not written: they are numerous, and the memory card of a Raspberry Pi wears out)
```

Renvoie : bool

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the client: written again by a client which has its own events
(imported here and not at the beginning of the file: these events import the class NetworkClient)
```

Renvoie : dict ({name of the operation: class of the event})

#### `get_event_text`

```python
get_event_text(event: Event)
```

```text
get the text of an event written in the log

    example:
        "network client disconnected: connection lost"
```

Renvoie : str

#### `get_event_log_level`

```python
get_event_log_level(event: Event)
```

```text
get the level of an event in the log
```

Renvoie : str (see LOG\_LEVELS)

#### `start_announcements`

```python
start_announcements(stopRequest: Event)
```

```text
method used by start for announce the client on the network in the background, until its stop
(a client listens on no port: its port is unknown. A client which can not be announced works normally)
```

Renvoie : bool (False if the client is not announced)

#### `keep_connection`

```python
keep_connection(stopRequest: Event)
```

```text
method executed in the background by start: it connects the client, receives the messages, and connects again after each cut, until the stop
    - the same failure is only told one time: a server which is off during one night does not fill the log
    - the wait between two tries becomes longer and longer: a server which restarts is not overloaded by its clients
```

Renvoie : None

#### `connect`

```python
connect(stopRequest: Event)
```

```text
open a connection and give the name of the client to the server
(the names are kept with the connection: if they are changed, they are used at the next one)
```

Renvoie : str (reason of the failure, "" if the client is connected)

#### `find_server`

```python
find_server(stopRequest: Event)
```

```text
method used by connect for find the server on the network from its name: it listens to the announcements during a few seconds
(only a program which knows the secret key can announce itself)
```

Renvoie : SennaHost (None if the server is not found, or if the stop is asked)

#### `identify`

```python
identify(server: dict, stopRequest: Event)
```

```text
method used by connect for send the first message, then wait for the answer of the server
    - the first good message of the server proves that the client is accepted: it is not always the answer, the server can send an event just before it
    - the server never says why it refuses a client: other secret key, other server name, too many clients...
```

Renvoie : str (reason of the failure, "" if the client is connected)

#### `listen_server`

```python
listen_server(server: dict, stopRequest: Event)
```

```text
receive the messages of the server until the end of the connection
```

Renvoie : None

#### `end_connection`

```python
end_connection(reason: str = '')
```

```text
close the connection and forget it
(reason: text written in the event, "" for a normal end. The event is only emitted if the server had accepted the client)
```

Renvoie : bool (False if there is no connection)

#### `receive_message`

```python
receive_message(server: dict, data: bytes)
```

```text
check a received data, then give its message to on_message
```

Renvoie : bool (True if the message is accepted)

#### `read_message`

```python
read_message(data: bytes)
```

```text
decrypt the received data and build its message
```

Renvoie : Message (None if the data can not be decrypted or is not a message)

#### `check_message`

```python
check_message(server: dict, message: Message)
```

```text
know if a message must be refused, an accepted message is remembered
    - operation: key of get_event_classes ("" if the message is accepted)
    - message: message which can be written in the event, None if nobody knows who wrote it
    - subEvent: reason of the refusal
```

Renvoie : dict ({"operation": str, "message": Message, "subEvent": str})

#### `is_message_too_old`

```python
is_message_too_old(message: Message)
```

```text
know if a message is too old
(a message signed before the start is refused: the client does not know anymore if it was already received)
```

Renvoie : bool

#### `remember_message`

```python
remember_message(message: Message)
```

```text
keep the uuid of an accepted message: somebody could copy it on the network and send it again
(the old ones are forgotten: they would be refused because of their age)
```

Renvoie : bool (False if the message was already received)

#### `process_message`

```python
process_message(message: Message)
```

```text
give an accepted message to on_message
(an error in the on_message of a mod never stops the client: it is given to on_event)
```

Renvoie : bool (False if on\_message failed)

#### `emit_event`

```python
emit_event(event: Event)
```

```text
write an event in the log, then give it to on_event
    - an error in the on_event of a mod never stops the client: it is only written in the log
    - an event created by the work of on_event is only written in the log: on_event would call itself without end
```

Renvoie : bool (False if on\_event is not called or failed)

#### `emit_network_client_event`

```python
emit_network_client_event(operation: str, subEvent: str = '')
```

```text
create an event about the client and emit it
(operation: key of get_event_classes, example: "started")
```

Renvoie : bool

#### `emit_message_event`

```python
emit_message_event(operation: str, message: Message = None, subEvent: str = '')
```

```text
create an event about a message and emit it
(operation: key of get_event_classes, example: "received". message: None if the message is not known)
```

Renvoie : bool

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the client
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the client has no log, or if the log can not be written)

#### `get_log_file`

```python
get_log_file()
```

```text
get the log of the client, with its informations
```

Renvoie : LogFile (None if the client has no log)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## NetworkServer

Fichier : [`classes/networks/networkServer.py`](../../../classes/networks/networkServer.py) · Hérite de : `MainClass`

```text
class which receives the messages of the other programs and sends them messages and events:
it works in the background, the program which starts it continues during this time

    life of a client (a program which connects to the server):
        it connects, then it has a few seconds for send a first message: this message gives its name to the server
        the server keeps the connection open: each side can send a message at any time
        the server can then send it a message (send_message) or an event (send_event), without waiting for a request

    a server visible from the network announces itself every few seconds: the clients can find it with its name only
    (see NetworkDiscoveryTool. A server on "127.0.0.1" is only for the programs of its computer: it is never announced)

    a received message is refused if:
        it is not encrypted and signed with the secret key of the server
        it is made for another program, or it does not come from the client of this connection
        it is too old, or it was signed before the start of the server
        it was already received

    example:
        class HomeServer(NetworkServer):
            def on_message(self, message):
                if message.messageSubject == "getTemperature":
                    self.send_message(message.messageSender, Message(messageSubject="temperature", messageContent={"value": 20.5}))

        server = HomeServer(networkServerName="homeAutomationSystem", networkServerAddress="0.0.0.0", readOnly=False)
        server.start(secretKey)
        server.send_event("kitchen", event)
```

**Paramètres de création ajoutés par cette classe**

- `networkServerName: str = ''`
- `networkServerAddress: str = '127.0.0.1'`
- `networkServerPort: int = 25050`
- `networkServerMaxClients: int = 32`
- `logFilePath: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `networkServerName` | oui | name of the server on the network, the clients write it in the messageRecipient of their messages (str) |
| `networkServerAddress` | oui | address of this computer on which the port is opened, used at the next start (str ("127.0.0.1": only the programs of this computer, "0.0.0.0": all the computers of the network)) |
| `networkServerPort` | oui | port listened by the server, used at the next start (int (0: the computer chooses a free port)) |
| `networkServerMaxClients` | oui | maximum number of connections at the same time (int) |
| `logFilePath` | oui | path of the log where the events are written, "" for write nothing (str) |
| `networkServerIsRunning` | non | allow to know if the server works in the background (bool) |
| `networkServerListenedPort` | non | port really opened (int (UNKNOWN\_NETWORK\_PORT: the server is not started)) |
| `networkServerClientsNames` | non | names of the connected clients, in alphabetical order (list(str)) |
| `networkServerClientsCount` | non | number of connected clients (int) |
| `networkServerRegistry` | non | registry given to start, it allows to build again the received events (ClassRegistry (None: the server was never started)) |

**Méthodes ajoutées par cette classe**

#### `start`

```python
start(secretKey: str, registry: ClassRegistry = None)
```

```text
open the port and start the server in the background
    - secretKey: key shared by all the programs, see Message.create_secret_key. It is never saved with the server
    - registry: registry which knows the classes of the mods, None for only use the classes of the core
(the server ends with the program: use wait at the end of a program which only has its server to do)
```

Renvoie : bool (False if the server is locked, already started, or if it can not start: the reason is in the event)

#### `stop`

```python
stop(timeout: float = 15)
```

```text
stop the server: the port and all the connections are closed, the on_message in progress is finished before
(timeout: maximum duration in seconds given to the works in progress)
```

Renvoie : bool (True if the server is stopped, False if it is locked, not started, or if a work in progress is too long)

#### `wait`

```python
wait(timeout: float = None)
```

```text
wait for the end of the server: the program does nothing else during this time
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (True if the server is stopped)

#### `join_threads`

```python
join_threads(duration: float)
```

```text
method used by stop and wait for wait for the end of one of the works in progress
(duration: maximum duration in seconds)
```

Renvoie : None

#### `send_message`

```python
send_message(clientName: str, message: Message)
```

```text
send a message to a connected client
    - the server sends a copy: it writes the sender, the recipient and the signature on it, the message given does not change
    - the same message can then be sent to several clients, and a received message can be sent to another client
    - True does not mean that the client has read the message: it must answer for confirm it
    - a client which does not answer anymore can block the method during a few seconds

    example:
        server.send_message("kitchen", Message(messageSubject="setLight", messageContent={"light": "on"}))
```

Renvoie : bool (True if the message is sent)

#### `send_message_to_all`

```python
send_message_to_all(message: Message)
```

```text
send a message to all the connected clients, one after the other
```

Renvoie : list(str) (names of the clients to which the message is sent)

#### `send_event`

```python
send_event(clientName: str, event: Event)
```

```text
send an event or an error to a connected client, at any time: a routine, an alert...
(the client builds it again with message.create_content_instance(registry, Event), the event of a mod must be in the two registries)

    example:
        server.send_event("kitchen", Event(event="routine", subEvent="good night"))
```

Renvoie : bool (True if the event is sent)

#### `send_event_to_all`

```python
send_event_to_all(event: Event)
```

```text
send an event or an error to all the connected clients, one after the other
```

Renvoie : list(str) (names of the clients to which the event is sent)

#### `create_event_message`

```python
create_event_message(event: Event)
```

```text
method used by send_event and send_event_to_all for put an event in a message
```

Renvoie : Message (None if the server was never started, if the event is not conform, or if its class is not in the registry)

#### `is_client_connected`

```python
is_client_connected(clientName: str)
```

```text
know if a client is connected
(a network cable which is unplugged is only noticed after about one minute)
```

Renvoie : bool

#### `get_client_connection`

```python
get_client_connection(clientName: str)
```

```text
method used by send_message for get the connection of a client from its name
```

Renvoie : dict (None if the client is not connected)

#### `get_client`

```python
get_client(clientName: str)
```

```text
get the informations of a known client from its name, even if it is disconnected
(it is the class kept by the server, not a copy: the program can complete its description, its tags, its extraData...)

    example:
        client = server.get_client("kitchen")
```

Renvoie : ServerClient (None if the client never came since the creation of the server)

#### `get_clients`

```python
get_clients()
```

```text
get the informations of all the known clients, connected or not
```

Renvoie : list(ServerClient) (in alphabetical order)

#### `forget_client`

```python
forget_client(clientName: str)
```

```text
forget a disconnected client (example: a Raspberry Pi which is not used anymore)
(it is not a ban: if the client comes back, it is known again)
```

Renvoie : bool (False if the server is locked, if the client is connected or not known)

#### `register_client`

```python
register_client(client: dict)
```

```text
method used by identify_client for note the connection of a client, it becomes known if it is its first one
```

Renvoie : bool (False if the connection is already ended or replaced)

#### `update_client`

```python
update_client(clientName: str, operation: str, address: str = '')
```

```text
write in a known client what happened to its connection
(operation: "connected", "disconnected" or "messageReceived". An error in the ServerClient of a mod never stops the server)
```

Renvoie : bool (False if the client is not known, if it is locked, or if its class failed)

#### `build_client`

```python
build_client(clientName: str)
```

```text
method used by register_client for get the ServerClient of a new client
(an error in the create_client of a mod never refuses a client: it receives a basic ServerClient)
```

Renvoie : ServerClient

#### `create_client`

```python
create_client(clientName: str)
```

```text
create the informations of a new client: written again for use a daughter of ServerClient
(the class must not be locked: the server writes in it the connections and the messages of the client)

    example:
        class HomeServer(NetworkServer):
            def create_client(self, clientName):
                return RoomClient(serverClientName=clientName, readOnly=False)
```

Renvoie : ServerClient

#### `on_message`

```python
on_message(message: Message)
```

```text
method called for each accepted message: written again for react to them (answer, send the message to another client...)
    - messageSender gives the name of the client
    - the messages are given one after the other: a long work delays the next ones

    example:
        class MyServer(NetworkServer):
            def on_message(self, message):
                event = message.create_content_instance(self.networkServerRegistry, Event)

                if isinstance(event, RamAlmostFull):
                    self.send_event_to_all(event)
```

Renvoie : None

#### `on_event`

```python
on_event(event: Event)
```

```text
method called for each event and each error of the server: written again for react to them (a client connects, a message is refused...)
(an event created by the work of on_event is not given to on_event: they would follow each other without end)

    example:
        class MyServer(NetworkServer):
            def on_event(self, event):
                if isinstance(event, NetworkServerClientDisconnected):
                    print(event.networkServerClientName)
```

Renvoie : None

#### `is_announced`

```python
is_announced()
```

```text
know if the server must be announced on the network
(written again by a mod which wants a discreet server: its clients then need its address)
```

Renvoie : bool (False if the server only listens to its own computer)

#### `is_event_logged`

```python
is_event_logged(event: Event)
```

```text
know if an event must be written in the log
(the messages sent and received without problem are not written: they are numerous, and the memory card of a Raspberry Pi wears out)
```

Renvoie : bool

#### `get_event_classes`

```python
get_event_classes()
```

```text
get the classes of the events of the server: written again by a server which has its own events
(imported here and not at the beginning of the file: these events import the class NetworkServer)
```

Renvoie : dict ({name of the operation: class of the event})

#### `get_event_text`

```python
get_event_text(event: Event)
```

```text
get the text of an event written in the log

    example:
        "network server client connected: kitchen"
```

Renvoie : str

#### `get_event_log_level`

```python
get_event_log_level(event: Event)
```

```text
get the level of an event in the log
```

Renvoie : str (see LOG\_LEVELS)

#### `start_announcements`

```python
start_announcements(stopRequest: Event)
```

```text
method used by start for announce the server on the network in the background, until its stop
(a server which can not be announced works normally: only its clients without address can not find it)
```

Renvoie : bool (False if the server is not announced)

#### `listen_connections`

```python
listen_connections(listener: socket, stopRequest: Event)
```

```text
method executed in the background by start: it waits for the new clients until the stop, then it closes the port and all the connections
(an error never stops the server: the next client is accepted)
```

Renvoie : None

#### `accept_client`

```python
accept_client(connection: socket, stopRequest: Event)
```

```text
keep a new connection and listen to it in the background
(the client has no name yet: its first message gives it)
```

Renvoie : bool (False if the connection is refused)

#### `listen_client`

```python
listen_client(client: dict, stopRequest: Event)
```

```text
method executed in the background for each client: it receives its messages until the end of its connection
(a client which does not send a good first message quickly is refused)
```

Renvoie : None

#### `end_client`

```python
end_client(client: dict)
```

```text
close the connection of a client and forget it
(it can be called several times: the event is only emitted the first time)
```

Renvoie : bool (False if it was already done)

#### `receive_message`

```python
receive_message(client: dict, data: bytes)
```

```text
check a received data, then give its message to on_message
```

Renvoie : bool (True if the message is accepted)

#### `read_message`

```python
read_message(data: bytes)
```

```text
decrypt the received data and build its message
```

Renvoie : Message (None if the data can not be decrypted or is not a message)

#### `check_message`

```python
check_message(client: dict, message: Message)
```

```text
know if a message must be refused, an accepted message is remembered
    - operation: key of get_event_classes ("" if the message is accepted)
    - message: message which can be written in the event, None if nobody knows who wrote it
    - subEvent: reason of the refusal
```

Renvoie : dict ({"operation": str, "message": Message, "subEvent": str})

#### `is_message_too_old`

```python
is_message_too_old(message: Message)
```

```text
know if a message is too old
(a message signed before the start is refused: the server does not know anymore if it was already received)
```

Renvoie : bool

#### `remember_message`

```python
remember_message(message: Message)
```

```text
keep the uuid of an accepted message: somebody could copy it on the network and send it again
(the old ones are forgotten: they would be refused because of their age)
```

Renvoie : bool (False if the message was already received)

#### `identify_client`

```python
identify_client(client: dict, clientName: str)
```

```text
give to a connection the name of its client, with its first message
(if this name is already connected, the old connection is closed: a computer which restarts does not close its old one)
```

Renvoie : bool (False if the connection is ended)

#### `process_message`

```python
process_message(message: Message)
```

```text
give an accepted message to on_message
(an error in the on_message of a mod never stops the server: it is given to on_event)
```

Renvoie : bool (False if on\_message failed)

#### `emit_event`

```python
emit_event(event: Event)
```

```text
write an event in the log, then give it to on_event
    - an error in the on_event of a mod never stops the server: it is only written in the log
    - an event created by the work of on_event is only written in the log: on_event would call itself without end
```

Renvoie : bool (False if on\_event is not called or failed)

#### `emit_network_server_event`

```python
emit_network_server_event(operation: str, subEvent: str = '', clientName: str = '')
```

```text
create an event about the server and emit it
(operation: key of get_event_classes, example: "started")
```

Renvoie : bool

#### `emit_client_event`

```python
emit_client_event(operation: str, clientName: str, subEvent: str = '')
```

```text
create an event about a known client and emit it
(operation: key of get_event_classes, example: "failedCreateClient")
```

Renvoie : bool

#### `emit_message_event`

```python
emit_message_event(operation: str, message: Message = None, subEvent: str = '')
```

```text
create an event about a message and emit it
(operation: key of get_event_classes, example: "received". message: None if the message is not known)
```

Renvoie : bool

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the server
(the folder of the log is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the server has no log, or if the log can not be written)

#### `get_log_file`

```python
get_log_file()
```

```text
get the log of the server, with its informations
```

Renvoie : LogFile (None if the server has no log)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ServerClient

Fichier : [`classes/networks/serverClient.py`](../../../classes/networks/serverClient.py) · Hérite de : `MainClass`

```text
class which keeps the informations of a client known by a network server:
the NetworkServer creates one for each program which connects to it, and keeps it when the program is disconnected

    difference with NetworkClient:
        NetworkClient: used by the program which connects, it opens the connection and sends the messages
        ServerClient: used by the server, it only describes this program (it sends nothing)

    example:
        client = server.get_client("kitchen")

        if client is not None and client.serverClientIsConnected == False:
            print(client.serverClientLastMessageDatetime)

    example of mod, a client which knows its room:
        class RoomClient(ServerClient):
            @property
            def room(self):
                return self.extraData.get("room", "")

        class HomeServer(NetworkServer):
            def create_client(self, clientName):
                return RoomClient(serverClientName=clientName, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `serverClientName: str = ''`
- `serverClientAddress: str = ''`
- `serverClientIsConnected: bool = False`
- `serverClientLastConnectionDatetime: datetime.datetime = None`
- `serverClientLastMessageDatetime: datetime.datetime = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `serverClientName` | oui | name of the client on the network, "" if it is unknown (str) |
| `serverClientAddress` | oui | last ip address of the client, "" if it is unknown, it is never written in an event (str) |
| `serverClientIsConnected` | oui | allow to know if the client is connected to the server (bool) |
| `serverClientLastConnectionDatetime` | oui | datetime of the last connection of the client, in UTC (datetime (None: never connected)) |
| `serverClientLastConnectionDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str ("": never connected)) |
| `serverClientLastMessageDatetime` | oui | datetime of the last message accepted by the server, in UTC (datetime (None: no message)) |
| `serverClientLastMessageDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str ("": no message)) |

**Méthodes ajoutées par cette classe**

#### `convert_client_datetime` *(statique)*

```python
convert_client_datetime(value: datetime, attributeName: str)
```

```text
convert a datetime of the client in UTC, a datetime without timezone is in the local time of the computer
```

Renvoie : datetime (None if the datetime is unknown)

#### `set_connected`

```python
set_connected(address: str = '')
```

```text
note that the client is connected, now
(address: ip address of the client, "" if it is unknown)
```

Renvoie : bool (False if the class is locked or if the address is not conform)

#### `set_disconnected`

```python
set_disconnected()
```

```text
note that the client is disconnected: its last address and its datetimes are kept
```

Renvoie : bool (False if the class is locked)

#### `set_message_received`

```python
set_message_received()
```

```text
note that the server has accepted a message of the client, now
```

Renvoie : bool (False if the class is locked)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## ExternalHost

Fichier : [`classes/networks/hosts/externalHost.py`](../../../classes/networks/hosts/externalHost.py) · Hérite de : `Host`

```text
class which keeps the informations of a computer which does not use senna, found on the network:
internet box, television, phone, printer... It is created by NetworkDiscoveryTool

    (hostName is the name given by the network, "" if the network does not know it)
    (hostPort is unknown: the discovery never tries the ports of the computers)

    example:
        for host in NetworkDiscoveryTool.find_external_hosts():
            print(host.hostName, host.hostAddress)
```

**Paramètres de création ajoutés par cette classe**

- `externalHostMacAddress: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `externalHostMacAddress` | oui | number of the network card, it stays the same when the ip address changes, "" if it is unknown, it is never written in an event (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_hidden_attributes_names`, `update`, `to_dict`, `from_dict`

## HostPairingReceiver

Fichier : [`classes/networks/hostPairings/hostPairingReceiver.py`](../../../classes/networks/hostPairings/hostPairingReceiver.py) · Hérite de : `HostPairing`

```text
class used by a new computer for receive the secret key of the central computer: it works in the background

    example:
        receiver = HostPairingReceiver(hostPairingName="homeAutomationEngine", readOnly=False)

        if receiver.start():
            print(receiver.hostPairingCode)
            receiver.wait()

        print(receiver.pairedHostName)

    the wait ends when:
        the secret key is received and saved
        too many bad codes were given
        nobody gave the code in time
        the stop method is called
    the code never works again after it: a new start gives a new one

    an existing secret key is never replaced: the files encrypted with it could not be read anymore
```

**Paramètres de création ajoutés par cette classe**

- `hostPairingAddress: str = '0.0.0.0'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `hostPairingAddress` | oui | address of this computer on which the port is opened, used at the next start (str ("0.0.0.0": all the computers of the network)) |
| `hostPairingCode` | non | code to type on the central computer (str ("" if the computer does not wait)) |
| `hostPairingListenedPort` | non | port really opened (int (UNKNOWN\_NETWORK\_PORT: the computer does not wait)) |

**Méthodes ajoutées par cette classe**

#### `start`

```python
start(duration: float = 600)
```

```text
create a code and wait for the secret key in the background
(duration: maximum duration of the wait in seconds, the code does not work anymore after it)
```

Renvoie : bool (False if it is not started: the reason is in hostPairingFailure and in the event)

#### `stop`

```python
stop(timeout: float = 20)
```

```text
stop to wait: the code does not work anymore, a pairing in progress is finished before
(timeout: maximum duration in seconds given to the pairing in progress)
```

Renvoie : bool (True if the wait is ended, False if the class is locked, not started, or if the pairing in progress is too long)

#### `wait`

```python
wait(timeout: float = None)
```

```text
wait for the end of the pairing
(timeout: maximum duration in seconds, None for wait until the end)
```

Renvoie : bool (True if the pairing is ended)

#### `listen_central`

```python
listen_central(listener: socket, stopRequest: Event, duration: float)
```

```text
method executed in the background: it waits for the central computer until the end of the pairing
```

Renvoie : None

#### `forget_code`

```python
forget_code(listener: socket, stopRequest: Event)
```

```text
method used at the end of a pairing: the code does not work anymore, the port is closed and the announcements end
```

Renvoie : None

#### `answer_central`

```python
answer_central(connection: socket)
```

```text
do all the steps of a pairing with a computer which connects
(this computer proves that it knows the code only after the other one: a stranger learns nothing)
```

Renvoie : str (reason of the failure, "" if the secret key is saved)

#### `receive_secret_key`

```python
receive_secret_key(connection: socket, pairingKey: str)
```

```text
method used by answer_central for receive the secret key, save it and confirm it
(if the confirmation is lost, the pairing has succeeded anyway: the secret key is saved)
```

Renvoie : str (reason of the failure, "" if it is saved)

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## HostPairingSender

Fichier : [`classes/networks/hostPairings/hostPairingSender.py`](../../../classes/networks/hostPairings/hostPairingSender.py) · Hérite de : `HostPairing`

```text
class used by the central computer for send the secret key to a new computer

    example:
        sender = HostPairingSender(hostPairingName="homeAutomationSystem", readOnly=False)

        for host in sender.find_waiting_hosts():
            print(host.hostName, host.hostAddress)

        if sender.pair_host(host.hostAddress, "K7QF-M2XA-9TRW", host.hostPort) == False:
            print(sender.hostPairingFailure)

    the code is read by the user on the screen of the new computer: it proves that the secret key goes to the good one
    the secret key is sent only after this proof: a computer which pretends to be the new one receives nothing useful
```

**Méthodes ajoutées par cette classe**

#### `find_waiting_hosts` *(statique)*

```python
find_waiting_hosts(duration: float = 0)
```

```text
find the new computers which wait for the secret key, see HostPairingTool.find_waiting_hosts
(anybody can send a false announcement: only the code proves that a computer is the good one)
```

Renvoie : list of SennaHost (in alphabetical order, \[\] if nothing is found)

#### `pair_host`

```python
pair_host(address: str, code: str, port: int = None)
```

```text
send the secret key to a new computer: the method waits for the end of the pairing
    - address: address of the new computer, given by find_waiting_hosts or read on its screen
    - code: code shown by the new computer
    - port: port of the new computer, None for hostPairingPort
```

Renvoie : bool (False if it fails: the reason is in hostPairingFailure and in the event)

#### `speak_to_new_host`

```python
speak_to_new_host(connection: socket, code: str, secretKey: str)
```

```text
method used by pair_host for do all the steps of the pairing
```

Renvoie : dict ({"failure": str (reason of the failure, "" if it succeeds), "name": str (name of the new computer, "" if it is not proved)})

#### `send_secret_key`

```python
send_secret_key(connection: socket, pairingKey: str, secretKey: str)
```

```text
method used by speak_to_new_host for send the secret key and wait for its confirmation
```

Renvoie : str (reason of the failure, "" if the secret key is saved by the new computer)

## NetworkTool

Fichier : [`classes/tools/networkTools/networkTool.py`](../../../classes/tools/networkTools/networkTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a network tool:
```

**Méthodes ajoutées par cette classe**

#### `find_host_addresses` *(statique)*

```python
find_host_addresses(host: str)
```

```text
find the ip addresses of a computer from its name
(an ip address gives itself. The search is done by the operating system: it can last a few seconds if the name is unknown)
```

Renvoie : list of str (\[\] if the computer is unknown)

#### `get_host_state` *(statique)*

```python
get_host_state(host: str, port: int, timeout: float = 0)
```

```text
know what happens when senna tries to reach a program of a computer
    - "connected": the program accepts the connections
    - "refused": the computer answers, but no program listens on this port
    - "timeout": nothing answers (computer off, or firewall)
    - "unreachable": the network does not allow to reach the computer
    - "unknownHost": the name of the computer is not found
```

Renvoie : str ("" if a value is not conform)

#### `get_host_response` *(statique)*

```python
get_host_response(host: str, port: int, timeout: float = 0)
```

```text
know what happens when senna tries to reach a program of a computer, and in how much time
    - state: see get_host_state
    - responseTime: duration of the connection in seconds, without the search of the name of the computer
        (UNKNOWN_RESPONSE_TIME if the program does not accept the connection: Windows waits about 2 seconds before saying that a connection is refused)
```

Renvoie : dict ({"state": str ("" if a value is not conform), "responseTime": float})

#### `get_local_address` *(statique)*

```python
get_local_address(connection: socket)
```

```text
get the ip address used by this computer for a connection
```

Renvoie : str ("" if the address is unknown)

#### `get_local_port` *(statique)*

```python
get_local_port(connection: socket)
```

```text
get the port used by this computer for a connection, or listened by start_listening
```

Renvoie : int (UNKNOWN\_NETWORK\_PORT if the port is unknown)

#### `get_remote_address` *(statique)*

```python
get_remote_address(connection: socket)
```

```text
get the ip address of the other computer of a connection
(an address is not a proof of identity, and it must never be written in an event)
```

Renvoie : str ("" if the address is unknown)

#### `get_remote_port` *(statique)*

```python
get_remote_port(connection: socket)
```

```text
get the port used by the other computer of a connection
```

Renvoie : int (UNKNOWN\_NETWORK\_PORT if the port is unknown)

#### `is_port_open` *(statique)*

```python
is_port_open(host: str, port: int, timeout: float = 0)
```

```text
know if a program accepts the connections on a port of a computer
```

Renvoie : bool

#### `is_host_online` *(statique)*

```python
is_host_online(host: str, port: int, timeout: float = 0)
```

```text
know if a computer answers, even if no program listens on the port
(a firewall can hide a computer: it is on, but the method gives False)
```

Renvoie : bool

#### `is_connection_alive` *(statique)*

```python
is_connection_alive(connection: socket)
```

```text
know if a connection is still open on the two sides
    - the data which wait to be received are not lost
    - a network cable which is unplugged is only noticed after about one minute
```

Renvoie : bool

#### `open_connection` *(statique)*

```python
open_connection(host: str, port: int, timeout: float = 0)
```

```text
connect senna to a program of a computer
(get_host_state gives the reason of a failure)
```

Renvoie : socket.socket (None if the connection is not opened)

#### `start_listening` *(statique)*

```python
start_listening(port: int, address: str = '1')
```

```text
open a port of this computer: the other programs can then connect to it
    - port: 0 for let the computer choose a free port, get_local_port gives it
    - address: address of this computer on which the port is opened
        "127.0.0.1": only the programs of this computer can connect
        "0.0.0.0": all the computers of the network can connect
```

Renvoie : socket.socket (None if the port can not be opened)

#### `accept_connection` *(statique)*

```python
accept_connection(listener: socket, timeout: float = 0)
```

```text
wait for the connection of another program
(listener: given by start_listening. It stays open: the method can be called again for the next connection)
```

Renvoie : socket.socket (None if nobody connects before the timeout)

#### `close_connection` *(statique)*

```python
close_connection(connection: socket)
```

```text
close a connection, or stop to listen a port
(a connection already closed can be closed again without problem)
```

Renvoie : bool (True if it is closed)

#### `send_data` *(statique)*

```python
send_data(connection: socket, data: bytes, timeout: float = 0, maxSize: int = 1048576)
```

```text
send bytes to the other program, which receives them with receive_data
    - an empty data (b"") is accepted: it allows to say "i am still there"
    - a data which is not conform or too big is refused, and the connection stays open
    - if the sending fails, the connection is closed: the other program could have received only a part of the data
    - only one thread can send at the same time on a connection
    - True does not mean that the other program has read the data: it must answer for confirm it
```

Renvoie : bool (True if all the data is sent)

#### `receive_data` *(statique)*

```python
receive_data(connection: socket, timeout: float = 0, maxSize: int = 1048576)
```

```text
wait for the bytes sent by send_data
    - timeout: maximum duration of the wait. When the data begins to arrive, NETWORK_TRANSFER_TIMEOUT is given for each of its two parts (size, content)
    - if nothing arrives before the timeout, the connection stays open: the method can be called again
    - if the data is too big, incomplete or too slow, the connection is closed: the next data could not be read
    - only one thread can receive at the same time on a connection
```

Renvoie : bytes (None if nothing is received or if the data is refused, is\_connection\_alive allows to know if the connection is lost)

#### `try_connection` *(statique)*

```python
try_connection(host: str, port: int, timeout: float = 0)
```

```text
method used by open_connection and get_host_state for try to connect senna to a program of a computer
(a computer can have several addresses: they are tried one after the other, and they share the timeout)
```

Renvoie : dict ({"connection": socket.socket (None if it is not opened), "state": str, see get\_host\_state, "responseTime": float, see get\_host\_response})

#### `configure_connection` *(statique)*

```python
configure_connection(connection: socket)
```

```text
prepare a new connection: a dead computer is noticed, and the small data are sent immediately
(an option refused by the computer is ignored: the connection works without it)
```

Renvoie : bool (True if all the options are accepted by the computer)

#### `send_bytes` *(statique)*

```python
send_bytes(connection: socket, data: bytes, timeout: float)
```

```text
method used by send_data for send bytes without their size
```

Renvoie : bool (True if all the bytes are sent)

#### `receive_bytes` *(statique)*

```python
receive_bytes(connection: socket, size: int, timeout: float)
```

```text
method used by receive_data for receive an exact number of bytes
(the bytes arrive in several parts: they are put together. If the connection is lost, it is closed)
```

Renvoie : bytes (shorter than asked if the timeout is reached or if the connection is lost)

## SennaHost

Fichier : [`classes/networks/hosts/sennaHost.py`](../../../classes/networks/hosts/sennaHost.py) · Hérite de : `Host`

```text
class which keeps the informations of a program which uses senna, found on the network:
it is created by NetworkDiscoveryTool when it receives the announcement of a NetworkServer or of a NetworkClient

    (hostName is the name of the program, sennaHostComputerName is the name of its computer: a computer can execute several programs)
    (the announcement is encrypted: a computer is a SennaHost only if it knows the secret key)

    example:
        host = NetworkDiscoveryTool.find_senna_host("homeAutomationSystem", secretKey)

        if host is not None:
            print(host.hostAddress, host.hostPort)
```

**Paramètres de création ajoutés par cette classe**

- `sennaHostRole: str = ''`
- `sennaHostComputerName: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `sennaHostRole` | oui | role of the program (str ("": unknown, SENNA\_HOST\_SERVER, SENNA\_HOST\_CLIENT, or the role chosen by a mod)) |
| `sennaHostComputerName` | oui | name of the computer which executes the program, "" if it is unknown (str) |

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## HostPairingTool

Fichier : [`classes/tools/networkTools/hostPairingTool.py`](../../../classes/tools/networkTools/hostPairingTool.py) · Hérite de : `NetworkTool`

```text
class contained all basic information/functionality of a host pairing tool: it protects the sending of the secret key to a new computer

    the new computer does not have the secret key: the usual messages of senna can not be used
    it shows a code, and the user types it on the central computer: this code never travels on the network

        example:
            code = HostPairingTool.create_pairing_code() -> "K7QF-M2XA-9TRW"

    protection, each pairing has its own key, mix of two things:
        1. a key created by the two computers from public keys (X25519): somebody who only listens can not find it, even if he knows the code later
        2. the code (Scrypt): somebody who takes the place of one of the computers does not know it, his key is then different
```

**Méthodes ajoutées par cette classe**

#### `create_pairing_code` *(statique)*

```python
create_pairing_code()
```

```text
create the code shown by a new computer, it must be used for only one pairing

    example:
        HostPairingTool.create_pairing_code() -> "K7QF-M2XA-9TRW"
```

Renvoie : str

#### `clean_pairing_code` *(statique)*

```python
clean_pairing_code(code: str)
```

```text
remove the spaces and the dashes of a code typed by the user, and write it in capital letters

    example:
        HostPairingTool.clean_pairing_code("k7qf m2xa 9trw") -> "K7QFM2XA9TRW"
```

Renvoie : str ("" if the value is not a text)

#### `create_private_key` *(statique)*

```python
create_private_key()
```

```text
create the private key of a computer: a new one for each pairing, it never leaves the memory
```

Renvoie : X25519PrivateKey (None if it is not created)

#### `get_public_key` *(statique)*

```python
get_public_key(privateKey: X25519PrivateKey)
```

```text
get the public key given to the other computer: everybody can see it
```

Renvoie : bytes (b"" if the private key is not conform)

#### `create_pairing_key` *(statique)*

```python
create_pairing_key(privateKey: X25519PrivateKey, newHostPublicKey: bytes, centralPublicKey: bytes, code: str)
```

```text
create the key which encrypts a pairing: the two computers find the same one, only if they have the same code
    - privateKey: private key of this computer, given by create_private_key
    - newHostPublicKey, centralPublicKey: public keys of the two computers, one of them is the one of this computer
    - the method lasts a fraction of second, on purpose: a program which tries codes is very slow
```

Renvoie : str (key used by EncryptionTool, "" if a value is not conform)

#### `create_hello` *(statique)*

```python
create_hello(publicKey: bytes)
```

```text
write the first data of a computer, with its public key: it is not encrypted
```

Renvoie : bytes (b"" if the public key is not conform)

#### `read_hello` *(statique)*

```python
read_hello(data: bytes)
```

```text
read the first data of the other computer
```

Renvoie : bytes (its public key, b"" if the data is refused)

#### `create_step` *(statique)*

```python
create_step(step: str, pairingKey: str, content: dict = None)
```

```text
write an encrypted data of a pairing
    - step: see the HOST_PAIRING_STEP values, the other computer awaits a precise step
    - content: informations of the step, they must be accepted by json
```

Renvoie : bytes (b"" if a value is not conform)

#### `read_step` *(statique)*

```python
read_step(data: bytes, step: str, pairingKey: str)
```

```text
read an encrypted data of a pairing
(refused: other code, other pairing, data modified, or other step than the awaited one)
```

Renvoie : dict (content of the step, None if the data is refused)

#### `send_waiting_announcement` *(statique)*

```python
send_waiting_announcement(name: str, port: int, address: str = '0')
```

```text
announce a new computer to all the computers of the local network, one time
    - name: name of the new computer
    - port: port on which it waits for the central computer
    - address: address of this computer used by the pairing, "0.0.0.0" for announce it on all its networks
(the code is never in the announcement)
```

Renvoie : bool (True if the announcement is sent on a network or more, it does not mean that somebody has received it)

#### `repeat_waiting_announcements` *(statique)*

```python
repeat_waiting_announcements(name: str, port: int, address: str, stopRequest: Event)
```

```text
method executed in the background by HostPairingReceiver: it announces the new computer every few seconds until its stop
```

Renvoie : None

#### `find_waiting_hosts` *(statique)*

```python
find_waiting_hosts(duration: float = 0)
```

```text
find the new computers which wait for the secret key: it listens to their announcements during all the duration
(a computer connected with a cable and with the wifi can be in the list two times, with two addresses: the two are good)
```

Renvoie : list of SennaHost (in alphabetical order, \[\] if nothing is found or if the duration is not conform)

#### `create_waiting_announcement` *(statique)*

```python
create_waiting_announcement(name: str, port: int)
```

```text
method used by send_waiting_announcement for write an announcement: it can not be encrypted, the new computer has no key
```

Renvoie : bytes (b"" if a value is not conform)

#### `read_waiting_announcement` *(statique)*

```python
read_waiting_announcement(data: bytes, address: str)
```

```text
method used by find_waiting_hosts for read an announcement
(address: address from which the data was received. The encrypted announcements of the other programs are ignored)
```

Renvoie : SennaHost (None if the announcement is refused)

## NetworkDiscoveryTool

Fichier : [`classes/tools/networkTools/networkDiscoveryTool.py`](../../../classes/tools/networkTools/networkDiscoveryTool.py) · Hérite de : `NetworkTool`

```text
class contained all basic information/functionality of a network discovery tool: it finds the computers of the local network

    two families of computers, daughters of Host:
        SennaHost: a program which uses senna. It announces itself every few seconds to all the network, and the tool listens
        ExternalHost: another computer (internet box, television, phone...). It says nothing: the tool tries all the addresses of the network

    example:
        for host in NetworkDiscoveryTool.find_hosts(secretKey):
            print(host.className, host.hostName, host.hostAddress)
```

**Méthodes ajoutées par cette classe**

#### `find_hosts` *(statique)*

```python
find_hosts(secretKey: str = '', duration: float = 0)
```

```text
find all the computers of the local network: first the programs which use senna, then the other computers
    - secretKey: key shared by the programs, "" for not search them (their computers are then in the list as ExternalHost)
    - duration: duration of the wait of the announcements in seconds, the search of the other computers can last a little longer
    - this computer is not in the list, but its programs which use senna are
```

Renvoie : list of Host (SennaHost and ExternalHost, \[\] if nothing is found or if a value is not conform)

#### `find_senna_hosts` *(statique)*

```python
find_senna_hosts(secretKey: str, duration: float = 0)
```

```text
find the programs which use senna: it listens to their announcements during all the duration
(the programs of this computer are found too, if they are visible from the network)
```

Renvoie : list of SennaHost (in alphabetical order, \[\] if nothing is found or if a value is not conform)

#### `find_senna_host` *(statique)*

```python
find_senna_host(name: str, secretKey: str, duration: float = 0)
```

```text
find a program which uses senna from its name: it ends as soon as the program is found

    example:
        NetworkDiscoveryTool.find_senna_host("homeAutomationSystem", secretKey)
```

Renvoie : SennaHost (None if the program is not found before the end of the duration)

#### `find_external_hosts` *(statique)*

```python
find_external_hosts(findNames: bool = True)
```

```text
find the computers of the local network, without knowing if they use senna
    - each address of the network receives an empty data: a computer which is on must then give its mac address, even with a firewall
    - no port is tried, and nothing is changed on the computers
    - a computer which has just been turned off can stay in the list during a few minutes
    - findNames: False for not search the names, the method is faster
    - the method lasts a few seconds
```

Renvoie : list of ExternalHost (sorted by address, without this computer, \[\] if nothing is found)

#### `get_local_networks` *(statique)*

```python
get_local_networks()
```

```text
get the local networks of this computer: one for each network card which is on and has a private ipv4 address
(a public address is ignored: senna never searches on internet)
```

Renvoie : list of dict ({"address": str (address of this computer), "network": ipaddress.IPv4Network}), \[\] if there is no network

#### `get_searched_addresses` *(statique)*

```python
get_searched_addresses(network: dict)
```

```text
get the addresses to try on a network
(network: given by get_local_networks. If it is too big, only the 256 addresses around this computer are tried)
```

Renvoie : list of str (without the address of this computer)

#### `get_neighbors` *(statique)*

```python
get_neighbors()
```

```text
get the computers seen a short time ago by the network cards of this computer
(the system keeps this list by itself: on Linux it is a file, on Windows and macOS the command arp gives it)
```

Renvoie : dict ({address: mac address}, {} if the list can not be read)

#### `get_host_names` *(statique)*

```python
get_host_names(addresses: list, timeout: float = 0)
```

```text
get the names of several computers from their addresses, at the same time
(the internet box generally knows them. timeout: maximum duration in seconds, the names which are not found before are "")
```

Renvoie : dict ({address: name ("" if it is unknown)})

#### `is_local_address` *(statique)*

```python
is_local_address(address: str)
```

```text
know if an address is the one of the computer itself ("127.0.0.1", "::1", "localhost"): nobody can use it from the network
```

Renvoie : bool

#### `is_computer_mac_address` *(statique)*

```python
is_computer_mac_address(macAddress: str)
```

```text
know if a mac address is the one of a computer
(refused: only zeros (no answer), and the addresses which speak to several computers, their first number is odd)
```

Renvoie : bool

#### `send_announcement` *(statique)*

```python
send_announcement(name: str, role: str, port: int, secretKey: str, address: str = '0')
```

```text
announce a program to all the computers of the local network, one time
    - name: name of the program
    - role: SENNA_HOST_SERVER, SENNA_HOST_CLIENT, or the role chosen by a mod
    - port: port listened by the program, UNKNOWN_NETWORK_PORT if it does not listen
    - secretKey: key shared by the programs, only the ones which know it can read the announcement
    - address: address of this computer used by the program, "0.0.0.0" for announce it on all its networks
```

Renvoie : bool (True if the announcement is sent on a network or more, it does not mean that somebody has received it)

#### `repeat_announcements` *(statique)*

```python
repeat_announcements(name: str, role: str, port: int, secretKey: str, address: str, stopRequest: Event)
```

```text
method executed in the background by NetworkServer and NetworkClient: it announces a program every few seconds until its stop
(the networks are read again each time: a cable plugged later is used immediately)
```

Renvoie : None

#### `start_listening_announcements` *(statique)*

```python
start_listening_announcements()
```

```text
open the port which receives the announcements
(several programs of the same computer can open it at the same time: each one receives all the announcements)
```

Renvoie : socket.socket (None if the port can not be opened, close it with close\_connection)

#### `receive_announcement` *(statique)*

```python
receive_announcement(listener: socket, secretKey: str, timeout: float = 0)
```

```text
wait for the announcement of a program which uses senna
(listener: given by start_listening_announcements. The bad announcements are ignored, the wait continues after them)
```

Renvoie : SennaHost (None if nothing good is received before the timeout)

#### `create_announcement` *(statique)*

```python
create_announcement(name: str, role: str, port: int, secretKey: str, address: str)
```

```text
method used by send_announcement for write an encrypted announcement
(the address is written in it: somebody who copies the announcement can not send it again from another computer)
```

Renvoie : bytes (b"" if a value is not conform)

#### `read_announcement` *(statique)*

```python
read_announcement(data: bytes, address: str, secretKey: str)
```

```text
method used by receive_announcement for check and read an announcement
    - address: address from which the data was received
    - refused: other secret key, data modified, too big, too old, or sent from another address than the one written in it
```

Renvoie : SennaHost (None if the announcement is refused)

#### `wake_up_addresses` *(statique)*

```python
wake_up_addresses(ownAddress: str, addresses: list)
```

```text
method used by find_external_hosts for try all the addresses of a network: the system must ask the mac address of each one before sending the data
(ownAddress: address of this computer on this network)
```

Renvoie : None

#### `read_linux_neighbors` *(statique)*

```python
read_linux_neighbors(text: str)
```

```text
method used by get_neighbors for read the file of Linux

    example of line:
        "192.168.1.1      0x1         0x2         a4:2b:b0:01:02:03     *        eth0"
```

Renvoie : dict ({address: mac address})

#### `read_command_neighbors` *(statique)*

```python
read_command_neighbors(text: str)
```

```text
method used by get_neighbors for read the text of the command arp: only the numbers are read, the words change with the language

    examples of line:
        Windows: "  192.168.1.1           a4-2b-b0-01-02-03     dynamique"
        macOS: "? (192.168.1.1) at a4:2b:b0:1:2:3 on en0 ifscope [ethernet]"
```

Renvoie : dict ({address: mac address})

#### `find_host_name` *(statique)*

```python
find_host_name(address: str)
```

```text
method used by get_host_names for ask to the network the name of a computer
```

Renvoie : str ("" if the name is unknown or not conform)
