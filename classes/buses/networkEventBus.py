"""core imports"""
from globalValues import NETWORK_BUS_REFUSED_CLASSES
from globalValues import NETWORK_BUS_SUBSCRIBER
from globalValues import NETWORK_EVENT_SUBJECT
from classes.buses.eventBus import *
from classes.messages.message import Message
from classes.networks.networkClient import NetworkClient
from classes.networks.networkServer import NetworkServer

"""basic values"""
BASIC_DESCRIPTION = "instance of network event bus"
BASIC_CLASS_DESCRIPTION = "event bus shared by several computers: an event published on a Raspberry Pi arrives on the bus of the other ones"

class NetworkEventBus(EventBus):
    """
        event bus shared by several computers: an event published on a Raspberry Pi arrives on the bus of the other ones
            - everything goes through the central computer: a client only talks to the server, which gives the event to the other clients
            - only the classes of networkBusSharedClassesNames travel, in the two directions: by default, nothing

            heritage:
                MainClass
                Bus
                EventBus

            example (on the central computer, a client does the same with its NetworkClient and networkClientRegistry):
                eventBus = NetworkEventBus(busName="events", networkBusSharedClassesNames=["HomeAutomationDeviceEvent"], readOnly=False)

                class HomeServer(NetworkServer):
                    def on_message(self, message):
                        # one line: the events of the clients go on the bus
                        eventBus.receive_message(message)

                server = HomeServer(networkServerName="homeAutomationSystem", readOnly=False)
                server.start(secretKey, registry)
                eventBus.connect(server)
                eventBus.start()

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                busName: str
                busClassesNames: list(str)

                eventBusIsTraced: bool

                networkBusSharedClassesNames: list(str)

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                bus informations:
                    busName: name of the bus (str)
                    busClassesNames: names of the accepted classes of events, their daughters are accepted too ([] for all the events) (list(str))

                event bus informations:
                    eventBusIsTraced: True for give to on_event the way of each event, useful for find a problem but slow (bool)

                network event bus informations:
                    networkBusSharedClassesNames: names of the classes sent to the other computers and accepted from them, with their daughters ([] for nothing) (list(str))

                bus work informations (never saved: a bus loaded from a dict is not started, it has no subscriber and no connection):
                    busIsRunning: allow to know if the bus is started, or if a subscriber still works after the stop (bool) (readonly)
                    busSubscribersNames: names of the subscribers, in alphabetical order (list(str)) (readonly)
                    busSubscribersCount: number of subscribers (int) (readonly)
                    busElementsCount: number of events accepted since the creation of the bus (int) (readonly)
                    networkBusIsConnected: allow to know if the bus uses a NetworkServer or a NetworkClient (bool) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            with a BusManager (the events of the other computers then arrive on all its buses, an event is never given twice to a bus):
                busManager.add_bus(eventBus)
                eventBus.subscribe("local", busManager.publish)

            limits:
                - an event for a computer which is not connected at this moment is lost for it, it is not sent later
                - the class of an event must be in the registry of each program: the event of a mod needs the mod on each computer
                - the events of the network itself are never sent, see NETWORK_BUS_REFUSED_CLASSES

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkEventBus)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkEventBus)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkEventBus)

                check methods:
                    check_networkBusSharedClassesNames_conformity: method used for check the conformity of the networkBusSharedClassesNames attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                network methods:
                    connect: method used for give the NetworkServer or the NetworkClient to the bus (return: bool)
                    disconnect: method used for stop to share the events (return: bool)
                    receive_message: method used for publish the event of a message, called by the on_message of the server or of the client (return: bool)
                    send_network_event: method called for each shared event, in the thread of its subscriber (return: list(str))

                methods written again by the daughters and the mods:
                    is_event_shared: method used for know if an event can travel between the computers (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, networkBusSharedClassesNames: list = None, eventBusIsTraced: bool = False, busName: str = "", busClassesNames: list = None, id: int = 0, readOnly: bool = True, classType: str = "NetworkEventBus", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkEventBus", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EventBus.__init__(self,
                              eventBusIsTraced=eventBusIsTraced,
                              busName=busName,
                              busClassesNames=busClassesNames,
                              id=id,
                              readOnly=readOnly,
                              classType=classType,
                              description=description,
                              extraData=extraData,
                              classId=classId,
                              classLevel=classLevel,
                              classCode=classCode,
                              className=className,
                              isActive=isActive,
                              instanceVersion=instanceVersion,
                              classDescription=classDescription,
                              tags=tags,
                              sourceName=sourceName,
                              timeToLive=timeToLive,
                              priority=priority
                              )

            if networkBusSharedClassesNames is None:
                networkBusSharedClassesNames = []

            if BusSubscriber.check_names_conformity(networkBusSharedClassesNames):
                self._networkBusSharedClassesNames = list(networkBusSharedClassesNames)

                # NetworkServer or NetworkClient used by the bus: never saved
                self._networkLink = None

                # {uuid of an event received from the network: name of the computer which sent it}
                self._eventSenders = {}
            else:
                raise TypeError("networkBusSharedClassesNames must be a list of names")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def networkBusSharedClassesNames(self):
        # a copy: the list of the class is never modified from outside
        return list(self._networkBusSharedClassesNames)

    @networkBusSharedClassesNames.setter
    def networkBusSharedClassesNames(self, value):
        if self.readOnly == False:
            if BusSubscriber.check_names_conformity(value):
                self._networkBusSharedClassesNames = list(value)
                self.update_update_informations()
            else:
                raise TypeError("networkBusSharedClassesNames must be a list of names")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkBusIsConnected(self):
        return self._networkLink is not None

    @networkBusIsConnected.setter
    def networkBusIsConnected(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_networkBusSharedClassesNames_conformity(self):
        """
            method used for check the networkBusSharedClassesNames attribute conformity

                return:
                    bool
        """
        networkBusSharedClassesNamesIsConform = False

        if BusSubscriber.check_names_conformity(self._networkBusSharedClassesNames):
            networkBusSharedClassesNamesIsConform = True

        return networkBusSharedClassesNamesIsConform

    def check_attributes_conformity(self):
        """
            method used for check all attributes conformity of the class

                return:
                    bool
        """
        attributesAreConform = False

        if EventBus.check_attributes_conformity(self):
            if (self.check_networkBusSharedClassesNames_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """network methods"""
    def connect(self, networkLink):
        """
            method used for give the NetworkServer (central computer) or the NetworkClient (other computers) to the bus
            (the program starts and stops it itself. The events are sent by a subscriber of the bus: a slow network never delays the program)

                return:
                    bool (False if the bus is locked, already connected, or if it is not a server or a client)
        """
        success = False

        if self.readOnly == False and self.networkBusIsConnected == False:
            if self.check_attribute_type_conformity(networkLink, (NetworkServer, NetworkClient)):
                self._networkLink = networkLink

                if self.subscribe(NETWORK_BUS_SUBSCRIBER, self.send_network_event):
                    success = True
                else:
                    self._networkLink = None

        return success

    def disconnect(self):
        """
            method used for stop to share the events: the server or the client is not stopped

                return:
                    bool (False if the bus is locked or not connected)
        """
        success = False

        if self.networkBusIsConnected and self.unsubscribe(NETWORK_BUS_SUBSCRIBER):
            self._networkLink = None
            success = True

        return success

    def receive_message(self, message: Message):
        """
            method used for publish the event of a message: one line in the on_message of the server or of the client
            (the server and the client have already checked the signature of the message)

                return:
                    bool (False if it is not an event, if it is not shared, or if it was already received)
        """
        success = False
        event = None
        networkLink = self._networkLink

        if networkLink is not None and self.check_attribute_type_conformity(message, Message) and message.messageSubject == NETWORK_EVENT_SUBJECT:
            try:
                event = message.create_content_instance(self.get_network_registry(networkLink), Event)

                if event is not None and self.is_event_shared(event) == False:
                    event = None
            except Exception as error:
                event = None

        if event is not None:
            with self._busLock:
                if self.is_event_received(event) == False:
                    # noted before the publication: the event must not go back to its sender
                    self._eventSenders[event.uuid] = message.messageSender

                    if len(self._eventSenders) > MAX_BUS_EVENT_UUIDS:
                        del self._eventSenders[next(iter(self._eventSenders))]

            success = self.publish(event)

        return success

    def get_network_registry(self, networkLink):
        """
            method used by receive_message for get the registry of the server or of the client

                return:
                    ClassRegistry (None if it was never started)
        """
        if self.check_attribute_type_conformity(networkLink, NetworkServer):
            registry = networkLink.networkServerRegistry
        else:
            registry = networkLink.networkClientRegistry

        return registry

    def send_network_event(self, event: Event):
        """
            method called for each event of the bus, in the thread of its subscriber: it sends the shared ones
                - on the central computer: to all the clients, except the one which sent the event
                - on another computer: to the server, except if the event comes from it

                return:
                    list(str) (names of the computers to which the event is sent)
        """
        computersNames = []
        networkLink = self._networkLink
        senderName = self._eventSenders.get(event.uuid, "")

        if networkLink is not None and self.is_event_shared(event):
            if self.check_attribute_type_conformity(networkLink, NetworkServer):
                for clientName in networkLink.networkServerClientsNames:
                    if clientName != senderName and networkLink.send_event(clientName, event):
                        computersNames.append(clientName)

            elif senderName == "" and networkLink.networkClientIsConnected and networkLink.send_event(event):
                computersNames.append(networkLink.networkClientServerName)

        return computersNames

    """methods written again by the daughters and the mods"""
    def is_event_shared(self, event: Event):
        """
            method used for know if an event can travel between the computers, in the two directions
            (written again by a mod which wants another choice: keep the refused classes, each sending would start another one without end)

                return:
                    bool
        """
        isShared = False

        if BusSubscriber.have_class(event, self._networkBusSharedClassesNames) and BusSubscriber.have_class(event, NETWORK_BUS_REFUSED_CLASSES) == False:
            isShared = True

        return isShared

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "networkBusSharedClassesNames":
                        self.networkBusSharedClassesNames = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if EventBus.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (only the settings are saved: the subscribers and the connection are not)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = EventBus.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'networkBusSharedClassesNames': self.networkBusSharedClassesNames
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.networkBusSharedClassesNames = data['networkBusSharedClassesNames']

                    if EventBus.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{EventBus.__str__(self)}\
                networkBusSharedClassesNames: {self.networkBusSharedClassesNames}\n\
                networkBusIsConnected: {self.networkBusIsConnected}\n")
        else:
            return NOT_CONFORM_TEXT
