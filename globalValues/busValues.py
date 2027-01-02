"""bus values"""
# maximum number of elements which wait for a subscriber: over it, the new ones are lost for this subscriber (never for the other ones)
MAX_BUS_WAITING_ELEMENTS = 1000

# highest value accepted for this maximum: without limit, a blocked subscriber could fill the memory of a Raspberry Pi
BUS_WAITING_ELEMENTS_LIMIT = 100000

# part of the maximum under which the waiting list must come back before a new alert: without it, there would be an alert for each lost element
BUS_OVERLOAD_END_PART = 0.5

# maximum duration (in seconds) given to the subscribers for finish their work when a bus is stopped
BUS_STOP_TIMEOUT = 10

# number of uuid of events kept by an event bus: an event already received is not given a second time
MAX_BUS_EVENT_UUIDS = 2000

# names of the buses of a program, see create_core_manager of BusManager
EVENT_BUS = "events"
ERROR_BUS = "errors"
USER_BUS = "users"
DEVICE_BUS = "devices"
DOMICILE_BUS = "domiciles"
SCENARIO_BUS = "scenarios"
APPLICATION_BUS = "applications"
SYSTEM_BUS = "system"
NETWORK_BUS = "network"
NOTIFICATION_BUS = "notifications"

# classes of events accepted by each of these buses, [] for accept all the events
# (names and not classes: the core can be used without the home automation. The daughters of a class are accepted with it)
CORE_BUSES_CLASSES = {
    EVENT_BUS: [],
    ERROR_BUS: ["Error"],
    USER_BUS: ["UserEvent", "UserRightEvent", "ShortcutEvent"],
    DEVICE_BUS: ["HomeAutomationDeviceEvent", "HomeAutomationDeviceValueEvent", "ProtocolEvent", "ProtocolDeviceEvent"],
    DOMICILE_BUS: ["DomicileEvent", "PlaceEvent"],
    SCENARIO_BUS: ["ScenarioEvent", "ProgrammedTaskEvent"],
    APPLICATION_BUS: ["ApplicationEvent", "InterfaceEvent", "ModEvent", "GraphicThemeEvent"],
    SYSTEM_BUS: ["SystemEvent", "SystemComponentEvent", "SystemMonitorEvent", "ProcessEvent"],
    NETWORK_BUS: ["NetworkServerEvent", "NetworkClientEvent", "ServerClientEvent", "MessageEvent", "HostEvent", "HostPairingEvent"],
    NOTIFICATION_BUS: ["NotificationEvent", "NoteEvent", "TimerEvent", "BackupEvent", "ChildModeEvent"]
}

# name of the subscriber which sends the shared events to the other computers, see NetworkEventBus
NETWORK_BUS_SUBSCRIBER = "network"

# events never sent to the other computers: they are created by the sending itself, each sending would start another one without end
NETWORK_BUS_REFUSED_CLASSES = ["MessageEvent", "NetworkServerEvent", "NetworkClientEvent", "ServerClientEvent"]

# reasons of a failure, written in the subEvent or in the routingReason of the events
BUS_ALREADY_STARTED = "already started"
BUS_BAD_SUBSCRIBER = "subscriber not conform"
BUS_BAD_TIMEOUT = "timeout not conform"
BUS_DUPLICATED_NAME = "name already used"
BUS_LOCKED = "locked class"
BUS_NO_SUBSCRIBER = "no interested subscriber"
BUS_NOT_STARTED = "not started"
BUS_NOT_WANTED = "not wanted by the subscriber"
BUS_TOO_LONG = "a subscriber is still working"
BUS_TOO_MANY_ELEMENTS = "too many waiting elements"
BUS_UNKNOWN_NAME = "unknown name"
BUS_WORK_IN_PROGRESS = "the last work is not finished"
