"""extra import"""
import math
import time

"""core imports"""
from globalValues import HOME_AUTOMATION_ANSWER_LIMIT
from globalValues import HOME_AUTOMATION_DEVICE_REACHABLE
from globalValues import HOME_AUTOMATION_DEVICE_UNKNOWN
from globalValues import HOME_AUTOMATION_DEVICE_UNREACHABLE
from globalValues import HOME_AUTOMATION_SILENCE_LIMIT
from classes.monitors.monitor import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.buttonController import ButtonController
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceEvent import HomeAutomationDeviceEvent
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceReachable import HomeAutomationDeviceReachable
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnreachable import HomeAutomationDeviceUnreachable
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueEvent import HomeAutomationDeviceValueEvent
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestExpired import HomeAutomationDeviceValueRequestExpired

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the devices of a HomeAutomationDeviceManager and signals the ones which do not answer anymore and the contents asked which are never confirmed"

class HomeAutomationDeviceMonitor(Monitor):
    """
        class which watches the devices of a HomeAutomationDeviceManager and signals the ones which do not answer anymore and the contents asked which are never confirmed
        (it only signals: it never changes a device and never sends an order, the program decides)
            heritage:
                MainClass
                Monitor

            example:
                class MyMonitor(HomeAutomationDeviceMonitor):
                    def on_event(self, event):
                        if isinstance(event, HomeAutomationDeviceUnreachable):
                            print(event.targetHomeAutomationDeviceName, "does not answer")

                        elif isinstance(event, HomeAutomationDeviceValueRequestExpired):
                            # the order is forgotten: the door must not open in two hours, when its relay comes back
                            self.deviceManager.cancel_request(event.targetHomeAutomationDeviceUuid, event.targetHomeAutomationDeviceValueKey)

                monitor = MyMonitor(monitorName="devices", logFilePath="logs/devices.log", readOnly=False)
                monitor.set_device_manager(manager)
                monitor.start()

            example of mod, a sensor which sleeps for a long time:
                class GardenMonitor(HomeAutomationDeviceMonitor):
                    def get_silence_limit(self, device):
                        limit = HomeAutomationDeviceMonitor.get_silence_limit(self, device)

                        if device.has_role(HOME_AUTOMATION_ROLE_MEASURE):
                            limit = 3 * 86400

                        return limit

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

                monitorName: str
                monitorInterval: int or float (in seconds)
                logFilePath: str

                deviceAnswerLimit: int or float (in seconds)
                deviceSilenceLimit: int or float (in seconds)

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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    deviceAnswerLimit: duration given to a device for confirm a content asked, and for give its first answer after the start of the monitor, in seconds (float)
                    deviceSilenceLimit: duration without any sign of a device before the alert, in seconds (float)

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no manager):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorDeviceCount: number of devices, seen at the last check (int) (readonly)
                    monitorReachableDeviceCount: number of devices which answer, seen at the last check (int) (readonly)
                    deviceManager: manager of the watched devices, see set_device_manager (HomeAutomationDeviceManager (None: nothing is watched)) (readonly)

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

            events of a device:
                HomeAutomationDeviceUnreachable: the device does not answer anymore, or gives no sign since too long
                HomeAutomationDeviceReachable: the device answers again
                HomeAutomationDeviceValueRequestExpired: a content is asked since too long and the device did not confirm it, signaled only one time for each request

            limits:
                - the first answer of a device is normal: it is not signaled
                - a remote control which was not used is not signaled: it only speaks when somebody presses it
                - a disabled device (isActive: False) is not watched
                - a request is counted from the check which sees it: the alert can be late by one interval
                - the on_event of the manager must not call the monitor: each one could wait for the other without end

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceMonitor)

                check methods:
                    check_deviceAnswerLimit_conformity: method used for check the conformity of the deviceAnswerLimit attribute (return: bool)
                    check_deviceSilenceLimit_conformity: method used for check the conformity of the deviceSilenceLimit attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_device_manager: method used for give the manager of the devices to watch, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks: the next one learns the devices again (return: None)

                get methods:
                    get_device_state: method used for get the state of a device at the last check (return: str ("" if the device is not watched))
                    get_unreachable_devices: method used for get the devices in alert at the last check (return: list(HomeAutomationDevice))
                    get_silence_limit: method used for get the duration without sign allowed for a device, written again by a mod which knows its devices (return: float (in seconds))
                    get_answer_limit: method used for get the duration given to a device for confirm a value, written again by a mod which knows its devices (return: float (in seconds))

                device check methods:
                    run_checks: method executed in the background by start: it does the checks until the stop (return: None)
                    execute_check: work of the monitor, called at each check (return: bool (True if there is no alert, False if there is one or if the monitor has no manager))
                    check_devices: method used for check all the devices of the manager (return: bool (True if there is no alert))
                    check_device: method used for check one device: its silence, then its waiting values (return: bool (True if there is no alert))
                    check_silence: method used by check_device for know if the device answers, and signal the change (return: None)
                    change_device_state: method used for change the state of a device, before its event: on_event already sees the new state (return: None)
                    check_requests: method used by check_device for signal the contents asked since too long (return: bool (True if no request is expired))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the device and the key of the value (return: str)
                    emit_device_event: method used for create an event about a device and emit it (return: bool)
                    emit_request_expired: method used for create the event of a request which is not confirmed, and emit it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", deviceAnswerLimit: float = HOME_AUTOMATION_ANSWER_LIMIT, deviceSilenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
                             monitorName=monitorName,
                             monitorInterval=monitorInterval,
                             logFilePath=logFilePath,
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

            if self.check_duration_conformity(deviceAnswerLimit):
                if self.check_duration_conformity(deviceSilenceLimit):
                    self._deviceAnswerLimit = float(deviceAnswerLimit)
                    self._deviceSilenceLimit = float(deviceSilenceLimit)

                    # manager of the watched devices: never saved
                    self._deviceManager = None

                    self.forget_checks()
                else:
                    raise TypeError("deviceSilenceLimit must be a number of seconds, more than 0")
            else:
                raise TypeError("deviceAnswerLimit must be a number of seconds, more than 0")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def deviceAnswerLimit(self):
        return self._deviceAnswerLimit

    @deviceAnswerLimit.setter
    def deviceAnswerLimit(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._deviceAnswerLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("deviceAnswerLimit must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceSilenceLimit(self):
        return self._deviceSilenceLimit

    @deviceSilenceLimit.setter
    def deviceSilenceLimit(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._deviceSilenceLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("deviceSilenceLimit must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def deviceManager(self):
        return self._deviceManager

    @deviceManager.setter
    def deviceManager(self, value):
        raise PermissionError("readOnly attribute, see set_device_manager")

    @property
    def monitorDeviceCount(self):
        return len(self._watchedDevices)

    @monitorDeviceCount.setter
    def monitorDeviceCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorReachableDeviceCount(self):
        return len([watched for watched in self._watchedDevices.copy().values() if watched["state"] == HOME_AUTOMATION_DEVICE_REACHABLE])

    @monitorReachableDeviceCount.setter
    def monitorReachableDeviceCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_deviceAnswerLimit_conformity(self):
        """
            method used for check the deviceAnswerLimit attribute conformity

                return:
                    bool
        """
        deviceAnswerLimitIsConform = False

        if self.check_attribute_type_conformity(self.deviceAnswerLimit, float) and self.check_duration_conformity(self.deviceAnswerLimit):
            deviceAnswerLimitIsConform = True

        return deviceAnswerLimitIsConform

    def check_deviceSilenceLimit_conformity(self):
        """
            method used for check the deviceSilenceLimit attribute conformity

                return:
                    bool
        """
        deviceSilenceLimitIsConform = False

        if self.check_attribute_type_conformity(self.deviceSilenceLimit, float) and self.check_duration_conformity(self.deviceSilenceLimit):
            deviceSilenceLimitIsConform = True

        return deviceSilenceLimitIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Monitor.check_attributes_conformity(self):
            if self.check_deviceAnswerLimit_conformity() and self.check_deviceSilenceLimit_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_device_manager(self, deviceManager: HomeAutomationDeviceManager):
        """
            method used for give the manager of the devices to watch, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(deviceManager, HomeAutomationDeviceManager):
            with self._monitorLock:
                self._deviceManager = deviceManager
                # the devices of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks: the next one learns the devices again

                return:
                    None
        """
        # {uuid of the device: {"device", "state", "lastSeenDatetime", "lastSignTime", "requests": {key of the value: {"content", "startTime", "isSignaled"}}}}
        self._watchedDevices = {}

    """get methods"""
    def get_device_state(self, deviceUuid: str):
        """
            method used for get the state of a device at the last check: "unknown" (it did not answer yet), "reachable" or "unreachable"

                return:
                    str ("" if the device is not watched)
        """
        state = ""

        # copy: the monitor can forget the device at the same time
        watchedDevices = self._watchedDevices.copy()

        if deviceUuid in list(watchedDevices.keys()):
            state = watchedDevices[deviceUuid]["state"]

        return state

    def get_unreachable_devices(self):
        """
            method used for get the devices in alert at the last check

                return:
                    list(HomeAutomationDevice)
        """
        # copy: the monitor can check the devices at the same time
        return [watched["device"] for watched in self._watchedDevices.copy().values() if watched["state"] == HOME_AUTOMATION_DEVICE_UNREACHABLE]

    def get_silence_limit(self, device: HomeAutomationDevice):
        """
            method used for get the duration without sign allowed for a device, written again by a mod which knows its devices
            (a device which sleeps between two uses, a remote control for example: its silence is normal)

                return:
                    float (in seconds, math.inf: no limit)
        """
        silenceLimit = self.deviceSilenceLimit
        parts = HomeAutomationDeviceTool.get_device_parts(device)

        # a device which only has buttons sleeps too
        if isinstance(device, ButtonController) or (parts != [] and all(isinstance(part, ButtonController) for part in parts)):
            silenceLimit = math.inf

        protocolDevice = device.homeAutomationDeviceProtocolDevice

        if protocolDevice is not None:
            if protocolDevice.only_wakes_up_when_used():
                silenceLimit = math.inf

            # two wake ups missed: the device has a problem
            elif protocolDevice.wakes_up_alone():
                silenceLimit = max(silenceLimit, 2 * protocolDevice.protocolDeviceWakeUpInterval + self.deviceAnswerLimit)

        return silenceLimit

    def get_answer_limit(self, device: HomeAutomationDevice, value: HomeAutomationDeviceValue):
        """
            method used for get the duration given to a device for confirm a value, written again by a mod which knows its devices
            (example: a radiator with a battery only listens every 5 minutes, its protocol gives this duration)

                return:
                    float (in seconds, math.inf: no limit)
        """
        answerLimit = self.deviceAnswerLimit

        # a part has no ProtocolDevice: the one of its device is used
        wholeDevice = self.deviceManager.get_multi_device(device.uuid) or device
        protocolDevice = wholeDevice.homeAutomationDeviceProtocolDevice

        if protocolDevice is not None:
            if protocolDevice.only_wakes_up_when_used():
                answerLimit = math.inf
            elif protocolDevice.wakes_up_alone():
                answerLimit = protocolDevice.protocolDeviceWakeUpInterval + self.deviceAnswerLimit

        return answerLimit

    """device check methods"""
    def run_checks(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it does the checks until the stop

                return:
                    None
        """
        # the monitor was stopped before: the durations of the old checks do not follow the new ones
        with self._monitorLock:
            for watched in self._watchedDevices.values():
                watched["lastSignTime"] = time.monotonic()

                for request in watched["requests"].values():
                    request["startTime"] = time.monotonic()

        Monitor.run_checks(self, stopRequest)

    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if there is no alert, False if there is one or if the monitor has no manager)
        """
        success = False

        if self.deviceManager is not None:
            success = self.check_devices()

        return success

    def check_devices(self):
        """
            method used for check all the devices of the manager
            (an error on a device does not prevent the check of the others)

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            devices = [device for device in self.deviceManager.get_devices() if device.isActive]
            devicesUuids = [device.uuid for device in devices]

            # removed or disabled devices
            for deviceUuid in list(self._watchedDevices.keys()):
                if deviceUuid not in devicesUuids:
                    del self._watchedDevices[deviceUuid]

            for device in devices:
                try:
                    if self.check_device(device) == False:
                        success = False
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    self.emit_monitor_event("failedCheck", f"{device.homeAutomationDeviceName}: {type(error).__name__}")
                    success = False

        return success

    def check_device(self, device: HomeAutomationDevice):
        """
            method used for check one device: its silence, then its waiting values

                return:
                    bool (True if there is no alert)
        """
        with self._monitorLock:
            watched = self._watchedDevices.get(device.uuid)

            if watched is None:
                watched = {
                    "device": device,
                    "state": HOME_AUTOMATION_DEVICE_UNKNOWN,
                    "lastSeenDatetime": device.homeAutomationDeviceLastSeenDatetime,
                    "lastSignTime": time.monotonic(),
                    "requests": {}
                }
                self._watchedDevices[device.uuid] = watched

            # the manager can read its devices again: the instance is then another one
            watched["device"] = device

            self.check_silence(watched)
            requestsAreGood = self.check_requests(watched)

        return requestsAreGood and watched["state"] != HOME_AUTOMATION_DEVICE_UNREACHABLE

    def check_silence(self, watched: dict):
        """
            method used by check_device for know if the device answers, and signal the change
            (the durations are measured by the monitor: a change of the hour of the computer gives no alert)

                return:
                    None
        """
        device = watched["device"]

        if device.homeAutomationDeviceLastSeenDatetime != watched["lastSeenDatetime"]:
            watched["lastSeenDatetime"] = device.homeAutomationDeviceLastSeenDatetime
            watched["lastSignTime"] = time.monotonic()

        silence = time.monotonic() - watched["lastSignTime"]

        if device.homeAutomationDeviceIsReachable:
            if silence > self.get_silence_limit(device):
                self.change_device_state(watched, HOME_AUTOMATION_DEVICE_UNREACHABLE, f"no sign for {round(silence)} s")
            else:
                self.change_device_state(watched, HOME_AUTOMATION_DEVICE_REACHABLE)

        # just after the start of the program, the devices did not have the time to answer
        # (a device without limit of silence, a remote control for example, can stay unknown until its first sign)
        elif watched["state"] != HOME_AUTOMATION_DEVICE_UNKNOWN or (silence > self.deviceAnswerLimit and self.get_silence_limit(device) != math.inf):
            self.change_device_state(watched, HOME_AUTOMATION_DEVICE_UNREACHABLE)

    def change_device_state(self, watched: dict, state: str, subEvent: str = ""):
        """
            method used for change the state of a device, before its event: on_event already sees the new state

                return:
                    None
        """
        oldState = watched["state"]
        watched["state"] = state

        if state == HOME_AUTOMATION_DEVICE_UNREACHABLE and oldState != HOME_AUTOMATION_DEVICE_UNREACHABLE:
            self.emit_device_event(HomeAutomationDeviceUnreachable, watched["device"], subEvent)

        # from unknown: first answer, all is normal
        elif state == HOME_AUTOMATION_DEVICE_REACHABLE and oldState == HOME_AUTOMATION_DEVICE_UNREACHABLE:
            self.emit_device_event(HomeAutomationDeviceReachable, watched["device"], subEvent)

    def check_requests(self, watched: dict):
        """
            method used by check_device for signal the contents asked since too long

                return:
                    bool (True if no request is expired)
        """
        success = True
        device = watched["device"]
        requests = {}

        # the values of the parts of a MultiDevice are asked too: only its silence is common
        waitingValues = []

        for waitingDevice in [device] + HomeAutomationDeviceTool.get_device_parts(device):
            for value in waitingDevice.get_waiting_values():
                waitingValues.append((waitingDevice, value))

        for waitingDevice, value in waitingValues:
            # two parts can have a value with the same key
            key = (waitingDevice.uuid, value.homeAutomationDeviceValueKey)
            content = value.homeAutomationDeviceValueRequested
            request = watched["requests"].get(key)

            # another content is asked: it is another request (type: for python, True and 1 are the same)
            if request is None or (type(request["content"]), request["content"]) != (type(content), content):
                request = {"content": content, "startTime": time.monotonic(), "isSignaled": False}

            requests[key] = request

        # the requests which are not waiting anymore are forgotten
        watched["requests"] = requests

        for waitingDevice, value in waitingValues:
            request = requests[(waitingDevice.uuid, value.homeAutomationDeviceValueKey)]

            if time.monotonic() - request["startTime"] > self.get_answer_limit(waitingDevice, value):
                success = False

                if request["isSignaled"] == False:
                    request["isSignaled"] = True
                    self.emit_request_expired(waitingDevice, value, request["content"])

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class HomeAutomationDeviceMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStarted import HomeAutomationDeviceMonitorStarted
        from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorOperationEvents.homeAutomationDeviceMonitorStopped import HomeAutomationDeviceMonitorStopped
        from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedStartHomeAutomationDeviceMonitor import FailedStartHomeAutomationDeviceMonitor
        from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedStopHomeAutomationDeviceMonitor import FailedStopHomeAutomationDeviceMonitor
        from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorOperationErrors.failedCheckHomeAutomationDevices import FailedCheckHomeAutomationDevices

        return {
            "started": HomeAutomationDeviceMonitorStarted,
            "stopped": HomeAutomationDeviceMonitorStopped,
            "failedStart": FailedStartHomeAutomationDeviceMonitor,
            "failedStop": FailedStopHomeAutomationDeviceMonitor,
            "failedCheck": FailedCheckHomeAutomationDevices
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the device and the key of the value
            (never an address or a content: the events do not have the address, and a content can be private)

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)
        name = ""

        if self.check_attribute_type_conformity(event, HomeAutomationDeviceEvent):
            name = event.targetHomeAutomationDeviceName

        elif self.check_attribute_type_conformity(event, HomeAutomationDeviceValueEvent):
            name = f"{event.targetHomeAutomationDeviceName}, {event.targetHomeAutomationDeviceValueKey}"

        if name != "":
            text = f"{event.event}: {name}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_device_event(self, eventClass: type, device: HomeAutomationDevice, subEvent: str = ""):
        """
            method used for create an event about a device and emit it

                return:
                    bool
        """
        event = eventClass(subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(device)

        return self.emit_event(event)

    def emit_request_expired(self, device: HomeAutomationDevice, value: HomeAutomationDeviceValue, content):
        """
            method used for create the event of a request which is not confirmed, and emit it
            (the event contains the confirmed content and the asked one, except if the value is secret)

                return:
                    bool
        """
        event = HomeAutomationDeviceValueRequestExpired(sourceName=self.sourceName, readOnly=False)
        event.set_change(value, value.homeAutomationDeviceValueConfirmed, content)
        event.set_device(device)

        return self.emit_event(event)

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next check, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "deviceAnswerLimit":
                        self.deviceAnswerLimit = updateData[key]
                        success = True

                    elif key == "deviceSilenceLimit":
                        self.deviceSilenceLimit = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Monitor.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the work of the monitor is not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Monitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'deviceAnswerLimit': self.deviceAnswerLimit,
                    'deviceSilenceLimit': self.deviceSilenceLimit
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
                    self.deviceAnswerLimit = data['deviceAnswerLimit']
                    self.deviceSilenceLimit = data['deviceSilenceLimit']

                    if Monitor.from_dict(self, data):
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
            return (f"{Monitor.__str__(self)}\
                deviceAnswerLimit: {self.deviceAnswerLimit}\n\
                deviceSilenceLimit: {self.deviceSilenceLimit}\n\
                monitorDeviceCount: {self.monitorDeviceCount}\n\
                monitorReachableDeviceCount: {self.monitorReachableDeviceCount}\n")
        else:
            return NOT_CONFORM_TEXT
