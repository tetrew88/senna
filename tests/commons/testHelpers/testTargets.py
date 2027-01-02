"""
    targets used by the tests of the events and errors

        an event with a target copy some attributes of an instance (its target): the tests need to know for each kind of target:
            targetClass: class of the target
            setTargetMethods: names of the methods of the event used for set the target
            targetAttributes: name of the attribute of the event: name of the copied attribute of the target
            defaultValues: default values in the event of the attributes of the target
            corruptedAttributes: private attributes of the target, a target with a corrupted attribute must be refused

            build_source: return an instance which can be the target
            get_refused_sources: return the instances which can never be the target
            get_real_sources: return the steps of a real use, each step give (name of the step, instance, awaited values in the event)
            get_secret_sources: return instances which contain some SECRETS, the event must never contain them
"""

"""extra import"""
from pathlib import Path

"""core imports"""
from globalValues import *
from classes.mainClass import MainClass
from classes.applications.application import Application
from classes.events.event import Event
from classes.homeAutomation.domiciles.domicile import Domicile
from classes.homeAutomation.homeAutomationManagers.homeAutomationManager import HomeAutomationManager
from classes.homeAutomation.domiciles.places.place import Place
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.messages.message import Message
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.homeAutomation.protocolDevices.protocolDevice import ProtocolDevice
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice
from classes.homeAutomation.protocols.protocol import Protocol
from classes.mods.mod import Mod
from classes.mods.modManager import ModManager
from classes.monitors.applicationMonitor import ApplicationMonitor
from classes.monitors.domicileMonitor import DomicileMonitor
from classes.monitors.measureMonitor import MeasureMonitor
from classes.monitors.placeMonitor import PlaceMonitor
from classes.monitors.eventMonitor import EventMonitor
from classes.monitors.homeAutomationDeviceMonitor import HomeAutomationDeviceMonitor
from classes.monitors.protocolMonitor import ProtocolMonitor
from classes.monitors.modMonitor import ModMonitor
from classes.monitors.monitor import Monitor
from classes.monitors.networkMonitor import NetworkMonitor
from classes.monitors.processMonitor import ProcessMonitor
from classes.monitors.programmedTaskMonitor import ProgrammedTaskMonitor
from classes.monitors.scenarioMonitor import ScenarioMonitor
from classes.monitors.systemMonitor import SystemMonitor
from classes.monitors.userMonitor import UserMonitor
from classes.networks.hosts.externalHost import ExternalHost
from classes.networks.hosts.host import Host
from classes.networks.networkClient import NetworkClient
from classes.buses.bus import Bus
from classes.networks.hostPairings.hostPairing import HostPairing
from classes.networks.hostPairings.hostPairingReceiver import HostPairingReceiver
from classes.networks.networkServer import NetworkServer
from classes.networks.hosts.sennaHost import SennaHost
from classes.networks.serverClient import ServerClient
from classes.measureHistories.measureHistory import MeasureHistory
from classes.measureHistories.measureHistoryManager import MeasureHistoryManager
from classes.interfaces.interface import Interface
from classes.notifications.notification import Notification
from classes.notifications.notificationManager import NotificationManager
from classes.backups.backup import Backup
from classes.backups.backupManager import BackupManager
from classes.childModes.childMode import ChildMode
from classes.childModes.childModeManager import ChildModeManager
from classes.notes.note import Note
from classes.notes.noteManager import NoteManager
from classes.timers.timer import Timer
from classes.timers.timerManager import TimerManager
from classes.graphics.graphicTheme import GraphicTheme
from classes.graphics.graphicThemeManager import GraphicThemeManager
from classes.interfaces.graphicInterfaces.shortcut import Shortcut
from classes.interfaces.graphicInterfaces.shortcutManager import ShortcutManager
from classes.scenarios.scenario import Scenario
from classes.homeAutomation.scenarios.scenarioActions.deviceScenarioAction import DeviceScenarioAction
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.scenarios.scenarioActions.waitScenarioAction import WaitScenarioAction
from classes.homeAutomation.scenarios.scenarioConditions.deviceScenarioCondition import DeviceScenarioCondition
from classes.scenarios.scenarioConditions.scenarioCondition import ScenarioCondition
from classes.homeAutomation.scenarios.scenarioTriggers.deviceScenarioTrigger import DeviceScenarioTrigger
from classes.scenarios.scenarioTriggers.scenarioTrigger import ScenarioTrigger
from classes.programmedTasks.dailyProgrammedTask import DailyProgrammedTask
from classes.programmedTasks.programmedTask import ProgrammedTask
from classes.programmedTasks.programmedTaskManager import ProgrammedTaskManager
from classes.registries.classRegistry import ClassRegistry
from classes.storages.elementManager import ElementManager
from classes.storages.elementStorage import ElementStorage
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from classes.systems.system import System
from classes.systems.systemComponents.systemComponent import SystemComponent
from classes.systems.systemComponents.operatingSystems.operatingSystem import OperatingSystem
from classes.systems.systemComponents.processors.processor import Processor
from classes.systems.systemComponents.systemStockages.systemStockage import SystemStockage
from classes.systems.systemComponents.systemStockages.ram import Ram
from classes.tools.tool import Tool
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool
from classes.tools.fileTools.bytesFileTool import BytesFileTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.fileTools.logFileTools.jsonLogFileTool import JsonLogFileTool
from classes.tools.fileTools.logFileTools.bytesLogFileTool import BytesLogFileTool
from classes.utils.files.file import File
from classes.utils.files.jsonFile import JsonFile
from classes.utils.files.bytesFile import BytesFile
from classes.utils.files.encryptedFile import EncryptedFile
from classes.utils.files.secretKeyFile import SecretKeyFile
from classes.utils.files.configFiles.configFile import ConfigFile
from classes.utils.files.configFiles.jsonConfigFile import JsonConfigFile
from classes.utils.files.configFiles.bytesConfigFile import BytesConfigFile
from classes.utils.files.configFiles.encryptedConfigFile import EncryptedConfigFile
from classes.utils.files.logFiles.logFile import LogFile
from classes.utils.files.logFiles.jsonLogFile import JsonLogFile
from classes.utils.files.logFiles.bytesLogFile import BytesLogFile
from classes.utils.files.logFiles.encryptedLogFile import EncryptedLogFile
from classes.utils.folders.folder import Folder
from classes.utils.processes.externalProcess import ExternalProcess
from classes.utils.processes.process import Process
from classes.utils.processes.sennaProcess import SennaProcess
from classes.utils.secretKeys.secretKey import SecretKey
from classes.users.admin import Admin
from classes.users.superUser import SuperUser
from classes.users.user import User
from classes.users.userRight import UserRight
from classes.persons.person import Person
from classes.persons.personAuthorization import PersonAuthorization
from classes.persons.personPreference import PersonPreference
from classes.users.userRightManager import UserRightManager
from classes.users.userSession import UserSession
from tests.commons.testHelpers.testPrograms import *

# secret key used by the tests for encrypt the files
FILE_SECRET_KEY = "cle-des-fichiers-chiffres-des-tests-0123456789"

# values written in the targets by the tests, they must never be in an event
SECRETS = ["valeur-secrete", "jeton-secret", "compte-secret", "198.51.100.7", "02:00:00:aa:bb:01", FILE_SECRET_KEY, "cd" * 32]

# first bytes of a png file
PNG_CONTENT = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"

# values shared by all the sources, different from the default values
SOURCE_VALUES = {"id": 55, "className": "CustomTarget", "classId": 12, "classCode": 0x120, "timeToLive": 3600, "readOnly": False}

class MainClassTarget:
    """
        target: any class of the core
    """
    targetClass = MainClass
    setTargetMethods = ["set_target_from_instance"]
    targetAttributes = {
        "targetId": "id",
        "targetClassUuid": "uuid",
        "targetClassName": "className",
        "targetClassId": "classId",
        "targetClassCode": "classCode"
    }
    defaultValues = {
        "targetId": 0,
        "targetClassUuid": "",
        "targetClassName": "",
        "targetClassId": 0,
        "targetClassCode": 0
    }
    corruptedAttributes = ["_id"]

    def build_source(self):
        return self.targetClass(**SOURCE_VALUES)

    def get_refused_sources(self):
        return ["not_an_instance", {"id": 666}, None]

    def get_awaited_values(self, source):
        """
            method used for get the values that the event must have after the copy of the source

                return:
                    dict
        """
        return {name: getattr(source, sourceName) for name, sourceName in self.targetAttributes.items()}

    def get_real_sources(self, directory: str):
        yield "source", self.build_source(), {"targetId": 55}

    def get_secret_sources(self, directory: str):
        yield self.targetClass(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


class EventTarget(MainClassTarget):
    """
        target: an event
    """
    targetClass = Event
    setTargetMethods = ["set_target_from_instance", "set_target_from_event"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetEventId": "eventId",
        "targetEventType": "eventType",
        "targetEventName": "event",
        "targetEventCode": "eventCode"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetEventId": 0,
        "targetEventType": "",
        "targetEventName": "",
        "targetEventCode": 0
    }
    corruptedAttributes = ["_id", "_eventId"]

    def build_source(self):
        return Event(**SOURCE_VALUES, eventId=77, eventType="customEvent", event="custom triggered", eventCode=202)

    def get_refused_sources(self):
        return [MainClass(id=666), *MainClassTarget.get_refused_sources(self)]


class ToolTarget(MainClassTarget):
    """
        target: a tool (targetClass is replaced in the tests of the events of a specific tool)
    """
    targetClass = Tool
    setTargetMethods = ["set_target_from_instance", "set_target_from_tool"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetToolId": "toolId",
        "targetToolType": "toolType",
        "targetToolName": "toolName",
        "targetToolVersion": "toolVersion"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetToolId": 0,
        "targetToolType": "",
        "targetToolName": "",
        "targetToolVersion": ""
    }
    corruptedAttributes = ["_id", "_toolName"]

    def __init__(self, targetClass=Tool):
        self.targetClass = targetClass

    def build_source(self):
        return self.targetClass(**SOURCE_VALUES, toolId=77, toolType="customTool", toolName="custom scanner", toolVersion="2.0.2")

    def get_refused_sources(self):
        refusedSources = [MainClass(id=666), *MainClassTarget.get_refused_sources(self)]

        # an event of a specific tool refuse the other tools
        if self.targetClass != Tool:
            refusedSources.append(Tool(id=666))

        return refusedSources

    def get_secret_sources(self, directory: str):
        yield self.targetClass(**SOURCE_VALUES, toolConfig={"password": "valeur-secrete"}, extraData={"token": "jeton-secret"})


class FolderTarget(MainClassTarget):
    """
        target: a folder
    """
    targetClass = Folder
    setTargetMethods = ["set_target_from_instance", "set_target_from_folder"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetFolderPath": "folderPath",
        "targetFolderName": "folderName",
        "targetFolderSize": "folderSize",
        "targetFolderFileCount": "folderFileCount"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetFolderPath": "",
        "targetFolderName": "",
        "targetFolderSize": -1,
        "targetFolderFileCount": -1
    }
    corruptedAttributes = ["_id", "_folderName"]

    def build_source(self):
        return Folder(**SOURCE_VALUES, folderPath=str(Path(__file__).parent), includeContent=True)

    def get_refused_sources(self):
        return [MainClass(id=666), File(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        folderPath = str(Path(directory) / "rapports été")
        folder = Folder(folderPath=folderPath, includeContent=True, readOnly=False)
        yield "folder not found", folder, {"targetFolderSize": -1, "targetFolderFileCount": -1}

        Path(folderPath).mkdir()
        assert folder.refresh() == True
        yield "empty folder", folder, {"targetFolderSize": 0, "targetFolderFileCount": 0}

        assert BytesFileTool.write_bytes_file(str(Path(folderPath) / "rapport.txt"), b"12345") == True
        assert folder.refresh() == True
        yield "folder with a file", folder, {"targetFolderSize": 5, "targetFolderFileCount": 1}


class ProcessTarget(MainClassTarget):
    """
        target: a program of the computer
    """
    targetClass = Process
    setTargetMethods = ["set_target_from_instance", "set_target_from_process"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetProcessPid": "processPid",
        "targetProcessName": "processName",
        "targetProcessStatus": "processStatus",
        "targetProcessStartDatetimeIsoFormat": "processStartDatetimeIsoFormat"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetProcessPid": -1,
        "targetProcessName": "",
        "targetProcessStatus": "",
        "targetProcessStartDatetimeIsoFormat": ""
    }
    corruptedAttributes = ["_id", "_processName"]

    def build_source(self):
        # program which executes the tests: it is always in progress
        return Process(**SOURCE_VALUES, processPid=ProcessTool.get_current_process_pid())

    def get_refused_sources(self):
        return [MainClass(id=666), Folder(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        process = Process(processCommand=WAITING_COMMAND, processDirectory=directory, readOnly=False)
        yield "program not started", process, {"targetProcessPid": -1, "targetProcessStatus": "", "targetProcessStartDatetimeIsoFormat": ""}

        try:
            assert process.start() == True
            startedValues = {"targetProcessPid": process.processPid, "targetProcessName": process.processName, "targetProcessStartDatetimeIsoFormat": process.processStartDatetimeIsoFormat}
            assert process.processStartDatetimeIsoFormat != ""
            yield "program in progress", process, startedValues
        finally:
            assert process.kill() == True

        # the event still tells which program it was
        yield "program ended", process, {**startedValues, "targetProcessStatus": ""}

    def get_secret_sources(self, directory: str):
        process = Process(processCommand=[*WAITING_COMMAND, "valeur-secrete", "--token=jeton-secret"], readOnly=False)
        yield process

        try:
            assert process.start() == True
            yield process
            yield Process(processPid=process.processPid)
        finally:
            assert process.kill() == True


class SennaProcessTarget(ProcessTarget):
    """
        target: a program started by senna
    """
    targetClass = SennaProcess
    corruptedAttributes = [*ProcessTarget.corruptedAttributes, "_sennaProcessStarterName"]

    def build_source(self):
        # program which executes the tests: it is always in progress
        return SennaProcess(**SOURCE_VALUES, processPid=ProcessTool.get_current_process_pid())

    def get_refused_sources(self):
        return [Process(id=666), ExternalProcess(id=666), *ProcessTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        process = SennaProcess(processCommand=WAITING_COMMAND, processDirectory=directory, readOnly=False)
        yield "program not started", process, {"targetProcessPid": -1, "targetProcessStatus": "", "targetProcessStartDatetimeIsoFormat": ""}

        try:
            assert process.start() == True
            startedValues = {"targetProcessPid": process.processPid, "targetProcessName": process.processName, "targetProcessStartDatetimeIsoFormat": process.processStartDatetimeIsoFormat}
            assert process.processStartDatetimeIsoFormat != ""
            yield "program in progress", process, startedValues
        finally:
            assert process.kill() == True

        yield "program ended", process, {**startedValues, "targetProcessStatus": ""}

    def get_secret_sources(self, directory: str):
        process = SennaProcess(processCommand=[*WAITING_COMMAND, "valeur-secrete", "--token=jeton-secret"], readOnly=False)
        yield process

        try:
            assert process.start() == True
            yield process
            yield SennaProcess(processPid=process.processPid)
        finally:
            assert process.kill() == True


class ExternalProcessTarget(ProcessTarget):
    """
        target: a program which was not started by senna
    """
    targetClass = ExternalProcess

    def build_source(self):
        # program which executes the tests: it is always in progress
        return ExternalProcess(**SOURCE_VALUES, processPid=ProcessTool.get_current_process_pid())

    def get_refused_sources(self):
        return [Process(id=666), SennaProcess(id=666), *ProcessTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        process = ExternalProcess(processPid=start_external_program(WAITING_COMMAND), readOnly=False)

        try:
            startedValues = {"targetProcessPid": process.processPid, "targetProcessName": process.processName, "targetProcessStartDatetimeIsoFormat": process.processStartDatetimeIsoFormat}
            assert process.processStartDatetimeIsoFormat != ""
            yield "program in progress", process, startedValues
        finally:
            assert process.kill() == True

        yield "program ended", process, {**startedValues, "targetProcessStatus": ""}

    def get_secret_sources(self, directory: str):
        process = ExternalProcess(processPid=start_external_program([*WAITING_COMMAND, "valeur-secrete", "--token=jeton-secret"]), readOnly=False)

        try:
            yield process
        finally:
            assert process.kill() == True


class ClassRegistryTarget(MainClassTarget):
    """
        target: a registry of classes
    """
    targetClass = ClassRegistry
    setTargetMethods = ["set_target_from_instance", "set_target_from_registry"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetRegistryClassesCount": "classesCount",
        "targetRegistryModClassesCount": "modClassesCount",
        "targetRegistryIsLocked": "readOnly"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetRegistryClassesCount": 0,
        "targetRegistryModClassesCount": 0,
        "targetRegistryIsLocked": False
    }
    corruptedAttributes = ["_id", "_modClasses"]

    def build_source(self):
        registry = ClassRegistry(**SOURCE_VALUES)

        # class of a mod
        registry.register_class(type("TestModClass", (Event,), {}))

        return registry

    def get_refused_sources(self):
        return [MainClass(id=666), Monitor(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        registry = ClassRegistry(readOnly=False)
        coreClassesCount = len(registry.coreClassesPaths)
        yield "registry without mod", registry, {"targetRegistryClassesCount": coreClassesCount, "targetRegistryModClassesCount": 0, "targetRegistryIsLocked": False}

        assert registry.register_class(type("TestModClass", (Event,), {})) == True
        yield "registry with a mod", registry, {"targetRegistryClassesCount": coreClassesCount + 1, "targetRegistryModClassesCount": 1}

        assert registry.lock() == True
        yield "locked registry", registry, {"targetRegistryIsLocked": True}


class MessageTarget(MainClassTarget):
    """
        target: a message sent by a program to another program
    """
    targetClass = Message
    setTargetMethods = ["set_target_from_instance", "set_target_from_message"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetMessageSender": "messageSender",
        "targetMessageRecipient": "messageRecipient",
        "targetMessageSubject": "messageSubject",
        "targetMessageContentName": "messageContentName"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetMessageSender": "",
        "targetMessageRecipient": "",
        "targetMessageSubject": "",
        "targetMessageContentName": ""
    }
    corruptedAttributes = ["_id", "_messageSender", "_messageContent"]

    def build_source(self):
        return Message(**SOURCE_VALUES, messageSender="kitchen", messageRecipient="homeAutomationSystem", messageSubject="alert", messageContentName="Event", messageContent=Event().to_dict())

    def get_refused_sources(self):
        return [MainClass(id=666), Monitor(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        message = Message(messageSender="kitchen", messageRecipient="homeAutomationSystem", messageSubject="getTemperature", readOnly=False)
        yield "request", message, {"targetMessageSender": "kitchen", "targetMessageRecipient": "homeAutomationSystem", "targetMessageSubject": "getTemperature", "targetMessageContentName": ""}

        assert message.set_content_from_instance(Event(), ClassRegistry()) == True
        yield "message with an event", message, {"targetMessageContentName": "Event"}

        assert message.sign(Message.create_secret_key()) == True
        yield "signed message", message, {"targetMessageSender": "kitchen", "targetMessageContentName": "Event"}

    def get_secret_sources(self, directory: str):
        yield Message(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, messageContent={"account": "compte-secret", "address": "198.51.100.7"})


"""programmed task"""
class ProgrammedTaskTarget(MainClassTarget):
    """
        target: a programmed task
    """
    targetClass = ProgrammedTask
    setTargetMethods = ["set_target_from_instance", "set_target_from_programmedTask"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetProgrammedTaskName": "programmedTaskName",
        "targetProgrammedTaskAction": "programmedTaskAction",
        "targetProgrammedTaskState": "programmedTaskState",
        "targetProgrammedTaskNextExecutionDatetimeIsoFormat": "programmedTaskNextExecutionDatetimeIsoFormat"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetProgrammedTaskName": "",
        "targetProgrammedTaskAction": "",
        "targetProgrammedTaskState": "",
        "targetProgrammedTaskNextExecutionDatetimeIsoFormat": ""
    }
    corruptedAttributes = ["_id", "_programmedTaskName", "_programmedTaskState"]

    def build_source(self):
        return DailyProgrammedTask(**SOURCE_VALUES, dailyProgrammedTaskTime="22:00", programmedTaskName="shutters", programmedTaskAction="closeShutters", programmedTaskActionParameters={"requestId": MainClass().uuid})

    def get_refused_sources(self):
        return [MainClass(id=666), Tool(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        task = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskName="shutters", programmedTaskAction="closeShutters", readOnly=False)
        nextExecution = task.programmedTaskNextExecutionDatetimeIsoFormat
        assert nextExecution != ""
        yield "waiting task", task, {"targetProgrammedTaskName": "shutters", "targetProgrammedTaskAction": "closeShutters", "targetProgrammedTaskState": "waiting", "targetProgrammedTaskNextExecutionDatetimeIsoFormat": nextExecution}

        assert task.start_execution() == True
        yield "task in progress", task, {"targetProgrammedTaskState": "running"}

        assert task.end_execution("ZeroDivisionError") == True
        yield "task crashed", task, {"targetProgrammedTaskName": "shutters", "targetProgrammedTaskState": "crashed"}

    def get_secret_sources(self, directory: str):
        yield DailyProgrammedTask(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, programmedTaskActionParameters={"account": "compte-secret", "address": "198.51.100.7"})


class ProgrammedTaskManagerTarget(MainClassTarget):
    """
        target: a manager which launches the programmed tasks
    """
    targetClass = ProgrammedTaskManager
    setTargetMethods = ["set_target_from_instance", "set_target_from_programmedTaskManager"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetProgrammedTaskManagerName": "programmedTaskManagerName",
        "targetProgrammedTaskManagerTasksCount": "programmedTasksCount",
        "targetProgrammedTaskManagerRunningTasksCount": "runningProgrammedTasksCount",
        "targetProgrammedTaskManagerIsRunning": "programmedTaskManagerIsRunning"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetProgrammedTaskManagerName": "",
        "targetProgrammedTaskManagerTasksCount": 0,
        "targetProgrammedTaskManagerRunningTasksCount": 0,
        "targetProgrammedTaskManagerIsRunning": False
    }
    corruptedAttributes = ["_id", "_programmedTaskManagerName", "_programmedTasksFilePath"]

    def build_source(self):
        manager = ProgrammedTaskManager(**SOURCE_VALUES, programmedTaskManagerName="home")

        # three tasks, one is in progress
        manager._programmedTasks = {name: DailyProgrammedTask(programmedTaskName=name) for name in ("shutters", "bins", "save")}
        manager._executions = {"shutters": 0.0}

        return manager

    def get_refused_sources(self):
        return [MainClass(id=666), Monitor(id=666), ProgrammedTask(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = ProgrammedTaskManager(programmedTaskManagerName="home", readOnly=False)
        yield "manager not started", manager, {"targetProgrammedTaskManagerName": "home", "targetProgrammedTaskManagerTasksCount": 0, "targetProgrammedTaskManagerRunningTasksCount": 0, "targetProgrammedTaskManagerIsRunning": False}

        try:
            assert manager.add_programmed_task(DailyProgrammedTask(programmedTaskName="shutters", readOnly=False)) == True
            assert manager.start() == True
            yield "manager started", manager, {"targetProgrammedTaskManagerTasksCount": 1, "targetProgrammedTaskManagerIsRunning": True}
        finally:
            assert manager.stop() == True

        yield "manager stopped", manager, {"targetProgrammedTaskManagerTasksCount": 1, "targetProgrammedTaskManagerIsRunning": False}

    def get_secret_sources(self, directory: str):
        manager = ProgrammedTaskManager(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, programmedTasksFilePath="compte-secret", logFilePath="valeur-secrete")
        manager._programmedTasks = {"jeton-secret": DailyProgrammedTask(programmedTaskName="jeton-secret", programmedTaskActionParameters={"account": "compte-secret"})}
        yield manager


class MeasureHistoryTarget(MainClassTarget):
    """
        target: the history of a measure
    """
    targetClass = MeasureHistory
    setTargetMethods = ["set_target_from_instance", "set_target_from_measure_history"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetMeasureHistoryType": "measureHistoryType",
        "targetMeasureHistoryPointsCount": "measureHistoryPointsCount",
        "targetMeasureHistoryUnit": "measureHistoryUnit",
        "targetMeasureHistorySourceId": "measureHistorySourceId",
        "targetMeasureHistorySourceName": "measureHistorySourceName",
        "targetMeasureHistoryPlaceId": "measureHistoryPlaceId"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetMeasureHistoryType": "",
        "targetMeasureHistoryPointsCount": 0,
        "targetMeasureHistoryUnit": "",
        "targetMeasureHistorySourceId": "",
        "targetMeasureHistorySourceName": "",
        "targetMeasureHistoryPlaceId": ""
    }
    corruptedAttributes = ["_id", "_measureHistoryType", "_measureHistoryPoints"]

    def build_source(self):
        points = [{"time": 300, "value": 20.5, "minimum": 20, "maximum": 21}, {"time": 600, "value": 21, "minimum": 21, "maximum": 21}]

        return MeasureHistory(**SOURCE_VALUES, measureHistoryType="temperature", measureHistoryUnit="\u00b0C", measureHistorySourceId="sensorId", measureHistorySourceName="sensor", measureHistoryPlaceId="kitchenId", measureHistoryPoints=points)

    def get_refused_sources(self):
        return [MainClass(id=666), Scenario(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = MeasureHistoryManager.create_computer_manager(directory)

        try:
            assert manager.record_measure("sensorId", "temperature", 20.5, "", "kitchenId", "sensor") == True
            awaitedValues = {"targetMeasureHistoryType": "temperature", "targetMeasureHistoryUnit": "\u00b0C", "targetMeasureHistorySourceId": "sensorId", "targetMeasureHistorySourceName": "sensor", "targetMeasureHistoryPlaceId": "kitchenId"}
            yield "history without its points", manager.get_histories()[0], {**awaitedValues, "targetMeasureHistoryPointsCount": 0}
            yield "history of a sensor", manager.get_history("sensorId", "temperature"), {**awaitedValues, "targetMeasureHistoryPlaceId": "", "targetMeasureHistoryPointsCount": 1}
        finally:
            assert manager.close() == True

    def get_secret_sources(self, directory: str):
        yield MeasureHistory(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, measureHistoryType="temperature")


"""scenario"""
class NotificationTarget(MainClassTarget):
    """
        target: a message for the users
    """
    targetClass = Notification
    setTargetMethods = ["set_target_from_instance", "set_target_from_notification"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetNotificationTitle": "notificationTitle",
        "targetNotificationCount": "notificationCount",
        "targetNotificationLevel": "notificationLevel",
        "targetNotificationSender": "notificationSender"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetNotificationTitle": "",
        "targetNotificationCount": 0,
        "targetNotificationLevel": "",
        "targetNotificationSender": ""
    }
    corruptedAttributes = ["_id", "_notificationTitle", "_notificationLevel"]

    def build_source(self):
        return Notification(**SOURCE_VALUES, notificationTitle="low battery", notificationLevel="warning", notificationSender="house", notificationCount=3)

    def get_refused_sources(self):
        return [MainClass(id=666), Scenario(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = NotificationManager.create_computer_manager(directory)

        for count in [1, 2]:
            assert manager.notify("low battery", "sensor of the corridor", "warning", "house") == True
            yield f"notification sent {count} times", manager.get_notifications()[0], {"targetNotificationTitle": "low battery", "targetNotificationCount": count, "targetNotificationLevel": "warning", "targetNotificationSender": "house"}

    def get_secret_sources(self, directory: str):
        yield Notification(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, notificationText="compte-secret")


class ShortcutTarget(MainClassTarget):
    """
        target: a shortcut of the task bar
    """
    targetClass = Shortcut
    setTargetMethods = ["set_target_from_instance", "set_target_from_shortcut"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetShortcutTitle": "shortcutTitle",
        "targetShortcutPosition": "shortcutPosition",
        "targetShortcutKind": "shortcutKind",
        "targetShortcutOwner": "shortcutOwner"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetShortcutTitle": "",
        "targetShortcutPosition": 0,
        "targetShortcutKind": "",
        "targetShortcutOwner": ""
    }
    corruptedAttributes = ["_id", "_shortcutTitle", "_shortcutKind"]

    def build_source(self):
        return Shortcut(**SOURCE_VALUES, shortcutTitle="music", shortcutKind="application", shortcutOwner="tetrew", shortcutPosition=3)

    def get_refused_sources(self):
        return [MainClass(id=666), Scenario(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = ShortcutManager.create_computer_manager(directory)

        for index, title in enumerate(["music", "film"]):
            assert manager.add_shortcut(Shortcut(shortcutTitle=title, shortcutKind="application", shortcutTarget=title, shortcutOwner="tetrew", readOnly=False)) == True
            yield f"shortcut {index}", manager.get_shortcuts("tetrew")[index], {"targetShortcutTitle": title, "targetShortcutPosition": index, "targetShortcutKind": "application", "targetShortcutOwner": "tetrew"}

    def get_secret_sources(self, directory: str):
        yield Shortcut(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, shortcutTarget="compte-secret")


class BackupTarget(MainClassTarget):
    """
        target: a copy of the choices of a user
    """
    targetClass = Backup
    setTargetMethods = ["set_target_from_instance", "set_target_from_backup"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetBackupCategory": "backupCategory",
        "targetBackupDate": "backupDate"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetBackupCategory": "",
        "targetBackupDate": ""
    }
    corruptedAttributes = ["_id", "_backupCategory", "_backupDate"]

    def build_source(self):
        return Backup(**SOURCE_VALUES, backupCategory="home", backupDate="2027-01-02T05:00:00+00:00", backupContent={"items": []})

    def get_refused_sources(self):
        return [MainClass(id=666), Shortcut(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = BackupManager.create_computer_manager(directory)
        assert manager.save_backup({"items": ["clock"]}, "home", "tetrew", "my home") == True
        backup = manager.get_backups()[0]
        yield "backup", backup, {"targetBackupCategory": "home", "targetBackupDate": backup.backupDate}

    def get_secret_sources(self, directory: str):
        yield Backup(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, backupName="compte-secret", backupOwner="auteur-secret", backupContent={"text": "contenu-secret"})


class ChildModeTarget(MainClassTarget):
    """
        target: the limits of a child
    """
    targetClass = ChildMode
    setTargetMethods = ["set_target_from_instance", "set_target_from_childMode"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetChildModeUserName": "childModeUserName",
        "targetChildModeState": "childModeState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetChildModeUserName": "",
        "targetChildModeState": ""
    }
    corruptedAttributes = ["_id", "_childModeUserName", "_childModeState"]

    def build_source(self):
        return ChildMode(**SOURCE_VALUES, childModeUserName="lea", childModeState="disabled")

    def get_refused_sources(self):
        return [MainClass(id=666), Shortcut(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = ChildModeManager.create_computer_manager(directory)
        assert manager.set_child_mode("lea", {"childModeDailyTime": 60}) == True
        yield "enabled child mode", manager.get_child_mode("lea"), {"targetChildModeUserName": "lea", "targetChildModeState": "enabled"}

        assert manager.set_child_mode("lea", {"childModeState": "disabled"}) == True
        yield "disabled child mode", manager.get_child_mode("lea"), {"targetChildModeUserName": "lea", "targetChildModeState": "disabled"}

    def get_secret_sources(self, directory: str):
        yield ChildMode(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, childModeItems=["compte-secret"])


class NoteTarget(MainClassTarget):
    """
        target: a note shared by the inhabitants
    """
    targetClass = Note
    setTargetMethods = ["set_target_from_instance", "set_target_from_note"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetNoteCategory": "noteCategory",
        "targetNoteState": "noteState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetNoteCategory": "",
        "targetNoteState": ""
    }
    corruptedAttributes = ["_id", "_noteText", "_noteState"]

    def build_source(self):
        return Note(**SOURCE_VALUES, noteText="bread", noteCategory="shopping", noteState="done")

    def get_refused_sources(self):
        return [MainClass(id=666), Shortcut(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = NoteManager.create_computer_manager(directory)
        assert manager.write_note("bread", "shopping", "tetrew") == True
        noteUuid = manager.get_notes()[0].uuid
        yield "note to do", manager.get_note(noteUuid), {"targetNoteCategory": "shopping", "targetNoteState": "toDo"}

        assert manager.set_note_done(noteUuid) == True
        yield "note done", manager.get_note(noteUuid), {"targetNoteCategory": "shopping", "targetNoteState": "done"}

    def get_secret_sources(self, directory: str):
        yield Note(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, noteText="compte-secret", noteAuthor="auteur-secret")


class TimerTarget(MainClassTarget):
    """
        target: a countdown
    """
    targetClass = Timer
    setTargetMethods = ["set_target_from_instance", "set_target_from_timer"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetTimerName": "timerName",
        "targetTimerState": "timerState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetTimerName": "",
        "targetTimerState": ""
    }
    corruptedAttributes = ["_id", "_timerName", "_timerState"]

    def build_source(self):
        return Timer(**SOURCE_VALUES, timerName="pasta", timerDuration=600, timerState="finished")

    def get_refused_sources(self):
        return [MainClass(id=666), Shortcut(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = TimerManager.create_computer_manager(directory)
        timer = manager.launch_timer("pasta", 600)
        yield "running timer", timer, {"targetTimerName": "pasta", "targetTimerState": "running"}

        assert manager.pause_timer(timer.uuid) == True
        yield "paused timer", manager.get_timer(timer.uuid), {"targetTimerName": "pasta", "targetTimerState": "paused"}

    def get_secret_sources(self, directory: str):
        yield Timer(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


class GraphicThemeTarget(MainClassTarget):
    """
        target: a theme of the windows
    """
    targetClass = GraphicTheme
    setTargetMethods = ["set_target_from_instance", "set_target_from_graphicTheme"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetGraphicThemeName": "themeName",
        "targetGraphicThemeAccent": "themeAccent"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetGraphicThemeName": "",
        "targetGraphicThemeAccent": ""
    }
    corruptedAttributes = ["_id", "_themeName", "_themeSizes"]

    def build_source(self):
        return GraphicTheme(**SOURCE_VALUES, themeName="sea", themeColors={"accent": "#2fd6f7"})

    def get_refused_sources(self):
        return [MainClass(id=666), Shortcut(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = GraphicThemeManager.create_computer_manager(directory)
        yield "theme of senna", manager.get_theme("contrast"), {"targetGraphicThemeName": "contrast", "targetGraphicThemeAccent": "#ffd500"}

        assert manager.add_theme(GraphicTheme(themeName="sea", themeColors={"accent": "#2fd6f7"})) == True
        yield "theme of the user", manager.get_theme("sea"), {"targetGraphicThemeName": "sea", "targetGraphicThemeAccent": "#2fd6f7"}

    def get_secret_sources(self, directory: str):
        yield GraphicTheme(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


class ScenarioTarget(MainClassTarget):
    """
        target: a scenario
    """
    targetClass = Scenario
    setTargetMethods = ["set_target_from_instance", "set_target_from_scenario"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetScenarioName": "scenarioName",
        "targetScenarioActionsCount": "scenarioActionsCount",
        "targetScenarioState": "scenarioState",
        "targetScenarioLastExecutionDatetimeIsoFormat": "scenarioLastExecutionDatetimeIsoFormat"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetScenarioName": "",
        "targetScenarioActionsCount": 0,
        "targetScenarioState": "",
        "targetScenarioLastExecutionDatetimeIsoFormat": ""
    }
    corruptedAttributes = ["_id", "_scenarioName", "_scenarioState"]

    def build_source(self):
        scenario = Scenario(**SOURCE_VALUES, scenarioName="good night", scenarioActions=[WaitScenarioAction(), DeviceScenarioAction()])

        # result of an execution
        scenario._scenarioState = "failed"
        scenario._scenarioLastExecutionDatetime = scenario.instantiationDatetime

        return scenario

    def get_refused_sources(self):
        return [MainClass(id=666), ScenarioAction(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        scenario = Scenario(scenarioName="good night", scenarioActions=[WaitScenarioAction(waitScenarioActionDuration=0.001)], readOnly=False)
        yield "scenario never launched", scenario, {"targetScenarioName": "good night", "targetScenarioActionsCount": 1, "targetScenarioState": "waiting", "targetScenarioLastExecutionDatetimeIsoFormat": ""}

        assert scenario.run() == True
        yield "scenario done", scenario, {"targetScenarioState": "succeeded", "targetScenarioLastExecutionDatetimeIsoFormat": scenario.scenarioLastExecutionDatetimeIsoFormat}

        assert scenario.add_action(DeviceScenarioAction()) == True
        assert scenario.run() == False
        yield "scenario with a failure", scenario, {"targetScenarioActionsCount": 2, "targetScenarioState": "failed"}

    def get_secret_sources(self, directory: str):
        yield Scenario(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, scenarioActions=[DeviceScenarioAction(deviceScenarioActionValueKey="code", deviceScenarioActionValueContent="compte-secret")])


class ScenarioActionTarget(MainClassTarget):
    """
        target: an action of a scenario, mother of all the actions
    """
    targetClass = ScenarioAction
    setTargetMethods = ["set_target_from_instance", "set_target_from_scenarioAction"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetScenarioActionName": "scenarioActionName"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetScenarioActionName": ""
    }
    corruptedAttributes = ["_id", "_scenarioActionName"]

    def build_source(self):
        return ScenarioAction(**SOURCE_VALUES, scenarioActionName="lights of the kitchen")

    def get_refused_sources(self):
        return [MainClass(id=666), Scenario(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        # the action is read from its scenario, after a save and a load
        scenario = Scenario(scenarioActions=[DeviceScenarioAction(scenarioActionName="door")])
        loadedScenario = Scenario.__init_from_bytes__(scenario.to_bytes())
        yield "action of a loaded scenario", loadedScenario.scenarioActions[0], {"targetClassName": "DeviceScenarioAction", "targetScenarioActionName": "door"}

    def get_secret_sources(self, directory: str):
        yield DeviceScenarioAction(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, deviceScenarioActionValueKey="code", deviceScenarioActionValueContent="compte-secret")


class ScenarioTriggerTarget(MainClassTarget):
    """
        target: a trigger of a scenario, mother of all the triggers
    """
    targetClass = ScenarioTrigger
    setTargetMethods = ["set_target_from_instance", "set_target_from_scenarioTrigger"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetScenarioTriggerName": "scenarioTriggerName"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetScenarioTriggerName": ""
    }
    corruptedAttributes = ["_id", "_scenarioTriggerName"]

    def build_source(self):
        return ScenarioTrigger(**SOURCE_VALUES, scenarioTriggerName="motion in the kitchen")

    def get_refused_sources(self):
        return [MainClass(id=666), Scenario(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        # the trigger is read from its scenario, after a save and a load
        scenario = Scenario(scenarioTriggers=[DeviceScenarioTrigger(scenarioTriggerName="door")])
        loadedScenario = Scenario.__init_from_bytes__(scenario.to_bytes())
        yield "trigger of a loaded scenario", loadedScenario.scenarioTriggers[0], {"targetClassName": "DeviceScenarioTrigger", "targetScenarioTriggerName": "door"}

    def get_secret_sources(self, directory: str):
        yield DeviceScenarioTrigger(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, deviceScenarioTriggerValueKey="code", deviceScenarioTriggerValueContent="compte-secret")


class ScenarioConditionTarget(MainClassTarget):
    """
        target: a condition of a scenario, mother of all the conditions
    """
    targetClass = ScenarioCondition
    setTargetMethods = ["set_target_from_instance", "set_target_from_scenarioCondition"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetScenarioConditionName": "scenarioConditionName"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetScenarioConditionName": ""
    }
    corruptedAttributes = ["_id", "_scenarioConditionName"]

    def build_source(self):
        return ScenarioCondition(**SOURCE_VALUES, scenarioConditionName="night")

    def get_refused_sources(self):
        return [MainClass(id=666), Scenario(id=666), Event(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        # the condition is read from its scenario, after a save and a load
        scenario = Scenario(scenarioConditions=[DeviceScenarioCondition(scenarioConditionName="door")])
        loadedScenario = Scenario.__init_from_bytes__(scenario.to_bytes())
        yield "condition of a loaded scenario", loadedScenario.scenarioConditions[0], {"targetClassName": "DeviceScenarioCondition", "targetScenarioConditionName": "door"}

    def get_secret_sources(self, directory: str):
        yield DeviceScenarioCondition(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, deviceScenarioConditionValueKey="code", deviceScenarioConditionValueContent="compte-secret")


"""secret key"""
class SecretKeyTarget(MainClassTarget):
    """
        target: a secret key in the memory of a program
    """
    targetClass = SecretKey
    setTargetMethods = ["set_target_from_instance", "set_target_from_secretKey"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetSecretKeyFingerprint": "secretKeyFingerprint",
        "targetSecretKeyIsValid": "secretKeyIsValid"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetSecretKeyFingerprint": "",
        "targetSecretKeyIsValid": False
    }
    corruptedAttributes = ["_id", "_secretKeyValue", "_secretKeyFingerprint"]

    def build_source(self):
        return SecretKey(**SOURCE_VALUES, secretKeyValue=FILE_SECRET_KEY)

    def get_refused_sources(self):
        return [MainClass(id=666), SecretKeyFile(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        secretKey = SecretKey(readOnly=False)
        yield "secret key not known", secretKey, {"targetSecretKeyFingerprint": "", "targetSecretKeyIsValid": False}

        assert secretKey.create_secret_key() == True
        yield "secret key created", secretKey, {"targetSecretKeyFingerprint": SecretKeyTool.get_secret_key_fingerprint(secretKey.secretKeyValue), "targetSecretKeyIsValid": True}

        yield "secret key received without its value", SecretKey.__init_from_dict__(secretKey.to_dict()), {"targetSecretKeyFingerprint": secretKey.secretKeyFingerprint, "targetSecretKeyIsValid": True}

    def get_secret_sources(self, directory: str):
        yield SecretKey(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, secretKeyValue=FILE_SECRET_KEY)


"""user"""
# fingerprint of a password only used by these tests
USER_PASSWORD_HASH = "scrypt$4$8$1$" + "ab" * 16 + "$" + "cd" * 32

class UserTarget(MainClassTarget):
    """
        target: the account of a user
    """
    targetClass = User
    setTargetMethods = ["set_target_from_instance", "set_target_from_user"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetUserName": "userName",
        "targetUserCategory": "userCategory"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetUserName": "",
        "targetUserCategory": ""
    }
    corruptedAttributes = ["_id", "_userName", "_userPasswordHash"]

    def build_source(self):
        return User(**SOURCE_VALUES, userName="tetrew", userPasswordHash=USER_PASSWORD_HASH)

    def get_refused_sources(self):
        return [MainClass(id=666), SecretKey(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        yield "account without name", User(), {"targetUserName": "", "targetUserCategory": "User"}
        yield "account of a person of the house", SuperUser(userName="lea"), {"targetUserName": "lea", "targetUserCategory": "SuperUser"}
        yield "account of an administrator", Admin(userName="tetrew", userPasswordHash=USER_PASSWORD_HASH), {"targetUserName": "tetrew", "targetUserCategory": "Admin"}

    def get_secret_sources(self, directory: str):
        yield User(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, userName="tetrew", userPasswordHash=USER_PASSWORD_HASH)


"""user right"""
class UserRightTarget(MainClassTarget):
    """
        target: a right of the users
    """
    targetClass = UserRight
    setTargetMethods = ["set_target_from_instance", "set_target_from_userRight"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetUserRightName": "userRightName",
        "targetUserRightText": "userRightText"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetUserRightName": "",
        "targetUserRightText": ""
    }
    corruptedAttributes = ["_id", "_userRightName", "_userRightText"]

    def build_source(self):
        return UserRight(**SOURCE_VALUES, userRightName="playMusic", userRightText="Ecouter la musique")

    def get_refused_sources(self):
        return [MainClass(id=666), User(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        yield "right without name", UserRight(), {"targetUserRightName": "", "targetUserRightText": ""}
        yield "right of the core", UserRightManager.create_core_rights()["openDoors"], {"targetUserRightName": "openDoors", "targetUserRightText": "Ouvrir portes et portails"}

    def get_secret_sources(self, directory: str):
        yield UserRight(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, userRightName="playMusic")


"""person"""
class PersonTarget(MainClassTarget):
    """
        target: a person of the house
    """
    targetClass = Person
    setTargetMethods = ["set_target_from_instance", "set_target_from_person"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetPersonName": "personName",
        "targetPersonStatus": "personStatus"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetPersonName": "",
        "targetPersonStatus": ""
    }
    corruptedAttributes = ["_id", "_personName", "_personStatus"]

    def build_source(self):
        return Person(**SOURCE_VALUES, personName="Léa", personStatus="guest")

    def get_refused_sources(self):
        return [MainClass(id=666), User(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        yield "person without name", Person(), {"targetPersonName": "", "targetPersonStatus": "resident"}
        yield "person with a birth date", Person(personName="Léa", personBirthDate="2019-03-08"), {"targetPersonName": "Léa", "targetPersonStatus": "resident"}

    def get_secret_sources(self, directory: str):
        yield Person(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, personName="Léa", personFirstName="compte-secret", personLastName="valeur-secrete", personPicturePath="jeton-secret", personContacts={"phone": "198.51.100.7"}, personPreferences={"lightColor": "valeur-secrete"})


"""person preference"""
class PersonPreferenceTarget(MainClassTarget):
    """
        target: a preference that the persons can have
    """
    targetClass = PersonPreference
    setTargetMethods = ["set_target_from_instance", "set_target_from_personPreference"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetPersonPreferenceName": "personPreferenceName",
        "targetPersonPreferenceText": "personPreferenceText"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetPersonPreferenceName": "",
        "targetPersonPreferenceText": ""
    }
    corruptedAttributes = ["_id", "_personPreferenceName", "_personPreferenceText"]

    def build_source(self):
        return PersonPreference(**SOURCE_VALUES, personPreferenceName="meteo.city", personPreferenceText="Ville")

    def get_refused_sources(self):
        return [MainClass(id=666), User(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        yield "preference without name", PersonPreference(), {"targetPersonPreferenceName": "", "targetPersonPreferenceText": ""}
        yield "preference of an application", PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceOwner="application:meteo"), {"targetPersonPreferenceName": "meteo.city", "targetPersonPreferenceText": "Ville"}

    def get_secret_sources(self, directory: str):
        yield PersonPreference(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, personPreferenceName="meteo.city")


"""person authorization"""
class PersonAuthorizationTarget(MainClassTarget):
    """
        target: what a program can read about the persons
    """
    targetClass = PersonAuthorization
    setTargetMethods = ["set_target_from_instance", "set_target_from_personAuthorization"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetPersonAuthorizationReader": "personAuthorizationReader",
        "targetPersonAuthorizationKind": "personAuthorizationKind"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetPersonAuthorizationReader": "",
        "targetPersonAuthorizationKind": ""
    }
    corruptedAttributes = ["_id", "_personAuthorizationReader", "_personAuthorizationKind"]

    def build_source(self):
        return PersonAuthorization(**SOURCE_VALUES, personAuthorizationReader="films", personAuthorizationKind="mod")

    def get_refused_sources(self):
        return [MainClass(id=666), User(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        yield "access without reader", PersonAuthorization(), {"targetPersonAuthorizationReader": "", "targetPersonAuthorizationKind": "application"}
        yield "access of an application", PersonAuthorization(personAuthorizationReader="meteo", personAuthorizationAllowedInformations=["language"]), {"targetPersonAuthorizationReader": "meteo", "targetPersonAuthorizationKind": "application"}

    def get_secret_sources(self, directory: str):
        yield PersonAuthorization(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, personAuthorizationReader="films")


"""network client"""
class NetworkClientTarget(MainClassTarget):
    """
        target: a client which connects a program to a server
    """
    targetClass = NetworkClient
    setTargetMethods = ["set_target_from_instance", "set_target_from_networkClient"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetNetworkClientName": "networkClientName",
        "targetNetworkClientServerName": "networkClientServerName",
        "targetNetworkClientIsConnected": "networkClientIsConnected",
        "targetNetworkClientIsRunning": "networkClientIsRunning"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetNetworkClientName": "",
        "targetNetworkClientServerName": "",
        "targetNetworkClientIsConnected": False,
        "targetNetworkClientIsRunning": False
    }
    corruptedAttributes = ["_id", "_networkClientName", "_networkClientServerAddress"]

    def build_source(self):
        return NetworkClient(**SOURCE_VALUES, networkClientName="kitchen", networkClientServerName="homeAutomationSystem")

    def get_refused_sources(self):
        return [MainClass(id=666), NetworkServer(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        secretKey = Message.create_secret_key()
        server = NetworkServer(networkServerName="homeAutomationSystem", networkServerPort=0, readOnly=False)
        client = NetworkClient(networkClientName="kitchen", networkClientServerName="homeAutomationSystem", readOnly=False)
        yield "client not started", client, {"targetNetworkClientName": "kitchen", "targetNetworkClientServerName": "homeAutomationSystem", "targetNetworkClientIsConnected": False, "targetNetworkClientIsRunning": False}

        try:
            assert server.start(secretKey) == True
            client.networkClientServerPort = server.networkServerListenedPort
            assert client.start(secretKey) == True
            assert client.wait_connection(10) == True
            yield "client connected", client, {"targetNetworkClientIsConnected": True, "targetNetworkClientIsRunning": True}
        finally:
            assert client.stop() == True
            assert server.stop() == True

        yield "client stopped", client, {"targetNetworkClientIsConnected": False, "targetNetworkClientIsRunning": False}

    def get_secret_sources(self, directory: str):
        yield NetworkClient(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, networkClientServerAddress="198.51.100.7", logFilePath="compte-secret")


"""network server"""
class NetworkServerTarget(MainClassTarget):
    """
        target: a server which receives the messages of the other programs
    """
    targetClass = NetworkServer
    setTargetMethods = ["set_target_from_instance", "set_target_from_networkServer"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetNetworkServerName": "networkServerName",
        "targetNetworkServerPort": "networkServerPort",
        "targetNetworkServerClientsCount": "networkServerClientsCount",
        "targetNetworkServerIsRunning": "networkServerIsRunning"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetNetworkServerName": "",
        "targetNetworkServerPort": 0,
        "targetNetworkServerClientsCount": 0,
        "targetNetworkServerIsRunning": False
    }
    corruptedAttributes = ["_id", "_networkServerName", "_networkServerAddress"]

    def build_source(self):
        return NetworkServer(**SOURCE_VALUES, networkServerName="homeAutomationSystem", networkServerPort=6060)

    def get_refused_sources(self):
        return [MainClass(id=666), Monitor(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        server = NetworkServer(networkServerName="homeAutomationSystem", networkServerPort=0, readOnly=False)
        yield "server not started", server, {"targetNetworkServerName": "homeAutomationSystem", "targetNetworkServerPort": 0, "targetNetworkServerClientsCount": 0, "targetNetworkServerIsRunning": False}

        try:
            assert server.start(Message.create_secret_key()) == True
            yield "server started", server, {"targetNetworkServerIsRunning": True}
        finally:
            assert server.stop() == True

        yield "server stopped", server, {"targetNetworkServerIsRunning": False}

    def get_secret_sources(self, directory: str):
        yield NetworkServer(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, networkServerAddress="198.51.100.7", logFilePath="compte-secret")


"""host pairing"""
class HostPairingTarget(MainClassTarget):
    """
        target: a pairing, which sends the secret key to a new computer
    """
    targetClass = HostPairing
    setTargetMethods = ["set_target_from_instance", "set_target_from_hostPairing"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetHostPairingName": "hostPairingName",
        "targetHostPairingPort": "hostPairingPort",
        "targetHostPairingRefusedCodesCount": "hostPairingRefusedCodesCount",
        "targetHostPairingIsRunning": "hostPairingIsRunning"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetHostPairingName": "",
        "targetHostPairingPort": 0,
        "targetHostPairingRefusedCodesCount": 0,
        "targetHostPairingIsRunning": False
    }
    corruptedAttributes = ["_id", "_hostPairingName", "_hostPairingPort"]

    def build_source(self):
        return HostPairing(**SOURCE_VALUES, hostPairingName="homeAutomationSystem", hostPairingPort=6060)

    def get_refused_sources(self):
        return [MainClass(id=666), NetworkServer(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        receiver = HostPairingReceiver(hostPairingName="homeAutomationEngine", hostPairingAddress="127.0.0.1", hostPairingPort=0, secretKeyFilePath=os.path.join(directory, "pairing.key"), readOnly=False)
        yield "pairing not started", receiver, {"targetHostPairingName": "homeAutomationEngine", "targetHostPairingPort": 0, "targetHostPairingRefusedCodesCount": 0, "targetHostPairingIsRunning": False}

        try:
            assert receiver.start() == True
            yield "pairing started", receiver, {"targetHostPairingIsRunning": True}
        finally:
            assert receiver.stop() == True

        yield "pairing stopped", receiver, {"targetHostPairingIsRunning": False}

    def get_secret_sources(self, directory: str):
        yield HostPairing(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, secretKeyFilePath="compte-secret")


"""bus"""
class BusTarget(MainClassTarget):
    """
        target: a bus, which carries the elements of the core between the classes
    """
    targetClass = Bus
    setTargetMethods = ["set_target_from_instance", "set_target_from_bus"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetBusName": "busName",
        "targetBusSubscribersCount": "busSubscribersCount",
        "targetBusElementsCount": "busElementsCount",
        "targetBusIsRunning": "busIsRunning"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetBusName": "",
        "targetBusSubscribersCount": 0,
        "targetBusElementsCount": 0,
        "targetBusIsRunning": False
    }
    corruptedAttributes = ["_id", "_busName", "_busClassesNames"]

    def build_source(self):
        return Bus(**SOURCE_VALUES, busName="events")

    def get_refused_sources(self):
        return [MainClass(id=666), NetworkServer(id=666), Message(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        bus = Bus(busName="users", readOnly=False)
        assert bus.subscribe("welcome", str) == True
        yield "bus not started", bus, {"targetBusName": "users", "targetBusSubscribersCount": 1, "targetBusElementsCount": 0, "targetBusIsRunning": False}

        try:
            assert bus.start() == True
            assert bus.publish(MainClass()) == True
            yield "bus started", bus, {"targetBusElementsCount": 1, "targetBusIsRunning": True}
        finally:
            assert bus.stop() == True

        yield "bus stopped", bus, {"targetBusElementsCount": 1, "targetBusIsRunning": False}

    def get_secret_sources(self, directory: str):
        yield Bus(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


"""application"""
class ApplicationTarget(MainClassTarget):
    """
        target: an application started by senna
    """
    targetClass = Application
    setTargetMethods = ["set_target_from_instance", "set_target_from_application"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetApplicationName": "applicationName",
        "targetApplicationState": "applicationState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetApplicationName": "",
        "targetApplicationState": ""
    }
    corruptedAttributes = ["_id", "_applicationName", "_applicationState"]

    def build_source(self):
        return Application(**SOURCE_VALUES, applicationName="weather")

    def get_refused_sources(self):
        return [MainClass(id=666), Process(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        application = Application(applicationName="weather", readOnly=False)
        yield "application not started", application, {"targetApplicationName": "weather", "targetApplicationState": "stopped"}

        # the real programs are started by the tests of the class Application: it would be too long for each event
        application._applicationState = "running"
        yield "application in progress", application, {"targetApplicationState": "running"}

        application._applicationState = "crashed"
        yield "application crashed", application, {"targetApplicationName": "weather", "targetApplicationState": "crashed"}

    def get_secret_sources(self, directory: str):
        yield Application(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, applicationDirectory="compte-secret", applicationDescription="valeur-secrete")


class InterfaceTarget(MainClassTarget):
    """
        target: an interface enabled by senna
    """
    targetClass = Interface
    setTargetMethods = ["set_target_from_instance", "set_target_from_interface"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetInterfaceName": "interfaceName",
        "targetInterfaceState": "interfaceState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetInterfaceName": "",
        "targetInterfaceState": ""
    }
    corruptedAttributes = ["_id", "_interfaceName"]

    def build_source(self):
        return Interface(**SOURCE_VALUES, interfaceName="graphicInterface")

    def get_refused_sources(self):
        return [MainClass(id=666), Process(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        interface = Interface(interfaceName="graphicInterface", readOnly=False)
        yield "interface closed", interface, {"targetInterfaceName": "graphicInterface", "targetInterfaceState": "closed"}

        # the real programs are started by the tests of the class Interface: it would be too long for each event
        for state in ["open", "crashed", "spared"]:
            interface.get_interface_state = lambda state=state: state
            yield f"interface {state}", interface, {"targetInterfaceState": state}

    def get_secret_sources(self, directory: str):
        yield Interface(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, interfaceDirectory="compte-secret", interfaceLauncherPath="valeur-secrete")


"""mod"""
class ModTarget(MainClassTarget):
    """
        target: a mod enabled by senna
    """
    targetClass = Mod
    setTargetMethods = ["set_target_from_instance", "set_target_from_mod"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetModName": "modName",
        "targetModState": "modState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetModName": "",
        "targetModState": ""
    }
    corruptedAttributes = ["_id", "_modName", "_modState"]

    def build_source(self):
        return Mod(**SOURCE_VALUES, modName="weather")

    def get_refused_sources(self):
        return [MainClass(id=666), Application(id=666), Tool(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        mod = Mod(modName="weather", readOnly=False)
        yield "mod not enabled", mod, {"targetModName": "weather", "targetModState": "disabled"}

        mod.set_mod_state("enabled")
        yield "mod enabled", mod, {"targetModState": "enabled"}

        mod.set_mod_state("crashed")
        yield "mod crashed", mod, {"targetModName": "weather", "targetModState": "crashed"}

    def get_secret_sources(self, directory: str):
        yield Mod(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, modDirectory="compte-secret", modDescription="valeur-secrete")


"""server client"""
class ServerClientTarget(MainClassTarget):
    """
        target: a client known by a server
    """
    targetClass = ServerClient
    setTargetMethods = ["set_target_from_instance", "set_target_from_serverClient"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetServerClientName": "serverClientName",
        "targetServerClientIsConnected": "serverClientIsConnected"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetServerClientName": "",
        "targetServerClientIsConnected": False
    }
    corruptedAttributes = ["_id", "_serverClientName", "_serverClientAddress"]

    def build_source(self):
        return ServerClient(**SOURCE_VALUES, serverClientName="kitchen", serverClientIsConnected=True)

    def get_refused_sources(self):
        return [MainClass(id=666), NetworkServer(id=666), NetworkClient(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        secretKey = Message.create_secret_key()
        server = NetworkServer(networkServerName="homeAutomationSystem", networkServerPort=0, readOnly=False)
        client = NetworkClient(networkClientName="kitchen", networkClientServerName="homeAutomationSystem", readOnly=False)

        try:
            assert server.start(secretKey) == True
            client.networkClientServerPort = server.networkServerListenedPort
            assert client.start(secretKey) == True
            assert client.wait_connection(10) == True
            yield "client connected", server.get_client("kitchen"), {"targetServerClientName": "kitchen", "targetServerClientIsConnected": True}
        finally:
            assert client.stop() == True
            assert server.stop() == True

        yield "client disconnected", server.get_client("kitchen"), {"targetServerClientName": "kitchen", "targetServerClientIsConnected": False}

    def get_secret_sources(self, directory: str):
        yield ServerClient(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, serverClientAddress="198.51.100.7")


"""host"""
class HostTarget(MainClassTarget):
    """
        target: a computer watched by a network monitor
    """
    targetClass = Host
    setTargetMethods = ["set_target_from_instance", "set_target_from_host"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetHostName": "hostName",
        "targetHostState": "hostState"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetHostName": "",
        "targetHostState": ""
    }
    corruptedAttributes = ["_id", "_hostName", "_hostAddress"]

    def build_source(self):
        return Host(**SOURCE_VALUES, hostName="nas", hostState="reachable")

    def get_refused_sources(self):
        return [MainClass(id=666), ServerClient(id=666), NetworkMonitor(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        listener = NetworkTool.start_listening(0)
        monitor = NetworkMonitor(hostFailureLimit=1, readOnly=False)

        try:
            # hostSlowLimit: the computer which executes the tests can be slow
            monitor.hostSlowLimit = 60
            assert monitor.add_host("nas", "127.0.0.1", NetworkTool.get_local_port(listener)) == True
            yield "host never checked", monitor.get_host("nas"), {"targetHostName": "nas", "targetHostState": "unknown"}

            assert monitor.check() == True
            yield "host reachable", monitor.get_host("nas"), {"targetHostName": "nas", "targetHostState": "reachable"}
        finally:
            assert NetworkTool.close_connection(listener) == True

        monitor.ask_host = lambda host: {"state": "timeout", "responseTime": -1.0}
        assert monitor.check() == False
        yield "host unreachable", monitor.get_host("nas"), {"targetHostName": "nas", "targetHostState": "unreachable"}

    def get_secret_sources(self, directory: str):
        yield Host(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, hostAddress="198.51.100.7")


class SennaHostTarget(HostTarget):
    """
        target: a program which uses senna, found on the network
    """
    targetClass = SennaHost
    corruptedAttributes = [*HostTarget.corruptedAttributes, "_sennaHostRole"]

    def build_source(self):
        return SennaHost(**SOURCE_VALUES, hostName="homeServer", hostState="reachable", sennaHostRole="server", sennaHostComputerName="raspberrypi")

    def get_refused_sources(self):
        return [Host(id=666), ExternalHost(id=666), *HostTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        secretKey = "k" * 64
        announcement = NetworkDiscoveryTool.create_announcement("homeServer", "server", 25050, secretKey, "192.0.2.1")
        yield "host announced", NetworkDiscoveryTool.read_announcement(announcement, "192.0.2.1", secretKey), {"targetHostName": "homeServer", "targetHostState": "reachable"}

    def get_secret_sources(self, directory: str):
        yield SennaHost(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, hostAddress="198.51.100.7")


class ExternalHostTarget(HostTarget):
    """
        target: a computer which does not use senna, found on the network
    """
    targetClass = ExternalHost
    corruptedAttributes = [*HostTarget.corruptedAttributes, "_externalHostMacAddress"]

    def build_source(self):
        return ExternalHost(**SOURCE_VALUES, hostName="box", hostState="reachable", externalHostMacAddress="a4:2b:b0:01:02:03")

    def get_refused_sources(self):
        return [Host(id=666), SennaHost(id=666), *HostTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        yield "host found", self.build_source(), {"targetHostName": "box", "targetHostState": "reachable"}

    def get_secret_sources(self, directory: str):
        yield ExternalHost(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, hostAddress="198.51.100.7", externalHostMacAddress="a4:2b:b0:01:02:03")


"""domicile"""
class DomicileTarget(MainClassTarget):
    """
        target: a domicile, with its rooms and its exteriors
    """
    targetClass = Domicile
    setTargetMethods = ["set_target_from_instance", "set_target_from_domicile"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetDomicileName": "domicileName",
        "targetDomicileStatus": "domicileStatus"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetDomicileName": "",
        "targetDomicileStatus": ""
    }
    corruptedAttributes = ["_id", "_domicileName", "_domicileStatus"]

    def build_source(self):
        return Domicile(**SOURCE_VALUES, domicileName="Maison", domicileStatus="occupied")

    def get_refused_sources(self):
        return [MainClass(id=666), Room(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        domicile = Domicile(domicileName="Maison", domicileStatus="occupied", readOnly=False)
        assert domicile.add_place(Room(placeName="Salon", placeType="livingRoom")) == True
        yield "domicile occupied", domicile, {"targetDomicileName": "Maison", "targetDomicileStatus": "occupied"}

        domicile.domicileStatus = "holiday"
        yield "domicile in holiday", domicile, {"targetDomicileName": "Maison", "targetDomicileStatus": "holiday"}

    def get_secret_sources(self, directory: str):
        yield Domicile(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


class PlaceTarget(MainClassTarget):
    """
        target: a place of a domicile, mother of the room and of the exterior
    """
    targetClass = Place
    setTargetMethods = ["set_target_from_instance", "set_target_from_place"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetPlaceName": "placeName",
        "targetPlaceType": "placeType"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetPlaceName": "",
        "targetPlaceType": ""
    }
    corruptedAttributes = ["_id", "_placeName", "_placeType"]

    def build_source(self):
        return Place(**SOURCE_VALUES, placeName="Salon", placeType="livingRoom")

    def get_refused_sources(self):
        return [MainClass(id=666), Domicile(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        # the place is read from its domicile, after a save and a load
        domicile = Domicile(domicileName="Maison", readOnly=False)
        source = self.build_source()
        assert domicile.add_place(source) == True

        loadedDomicile = Domicile.__init_from_bytes__(domicile.to_bytes())
        yield "place of a loaded domicile", loadedDomicile.get_place(source.placeId), {"targetPlaceName": source.placeName, "targetPlaceType": source.placeType}

    def get_secret_sources(self, directory: str):
        yield self.targetClass(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


class RoomTarget(PlaceTarget):
    """
        target: a room of a domicile
    """
    targetClass = Room
    corruptedAttributes = [*PlaceTarget.corruptedAttributes, "_roomFloor"]

    def build_source(self):
        return Room(**SOURCE_VALUES, placeName="Chambre", placeType="bedroom", roomFloor=1)

    def get_refused_sources(self):
        return [Place(id=666), Exterior(id=666), *PlaceTarget.get_refused_sources(self)]


class ExteriorTarget(PlaceTarget):
    """
        target: an exterior of a domicile
    """
    targetClass = Exterior

    def build_source(self):
        return Exterior(**SOURCE_VALUES, placeName="Jardin", placeType="garden")

    def get_refused_sources(self):
        return [Place(id=666), Room(id=666), *PlaceTarget.get_refused_sources(self)]


"""storages and managers of the home"""
class ElementStorageTarget(MainClassTarget):
    """
        target: a storage of elements (domiciles, devices...)
    """
    targetClass = ElementStorage
    setTargetMethods = ["set_target_from_instance", "set_target_from_elementStorage"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetStorageName": "storageName",
        "targetStorageIsOpen": "storageIsOpen"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetStorageName": "",
        "targetStorageIsOpen": False
    }
    corruptedAttributes = ["_id", "_storageName"]

    def build_source(self):
        return ElementStorage(**SOURCE_VALUES, storageName="domiciles")

    def get_refused_sources(self):
        return [MainClass(id=666), HomeAutomationManager(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        storage = EncryptedElementStorage(storageName="domiciles", storagePath=str(Path(directory) / "domiciles.sen"))
        yield "storage not opened", storage, {"targetStorageName": "domiciles", "targetStorageIsOpen": False}

        assert storage.open() == True
        yield "storage opened", storage, {"targetStorageName": "domiciles", "targetStorageIsOpen": True}

    def get_secret_sources(self, directory: str):
        storage = EncryptedElementStorage(**SOURCE_VALUES, storagePath=str(Path(directory) / "valeur-secrete" / "domiciles.sen"), extraData={"token": "jeton-secret"})
        assert storage.open() == True
        assert storage.save_element({"uuid": "valeur-secrete", "name": "jeton-secret"}) == True
        yield storage


class ElementManagerTarget(MainClassTarget):
    """
        target: a manager which keeps its elements in a storage
    """
    targetClass = ElementManager
    setTargetMethods = ["set_target_from_instance", "set_target_from_elementManager"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetManagerName": "managerName",
        "targetManagerIsOpen": "managerIsOpen"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetManagerName": "",
        "targetManagerIsOpen": False
    }
    corruptedAttributes = ["_id", "_managerName"]

    def build_source(self):
        return ElementManager(**SOURCE_VALUES, managerName="home")

    def get_refused_sources(self):
        return [MainClass(id=666), ElementStorage(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = ElementManager(managerName="home", readOnly=False)
        yield "manager not opened", manager, {"targetManagerName": "home", "targetManagerIsOpen": False}

        assert manager.open(ElementStorage()) == True
        yield "manager opened", manager, {"targetManagerName": "home", "targetManagerIsOpen": True}

    def get_secret_sources(self, directory: str):
        yield ElementManager(**SOURCE_VALUES, logFilePath="valeur-secrete.log", extraData={"token": "jeton-secret"})


class HomeAutomationManagerTarget(MainClassTarget):
    """
        target: a manager of the home (domiciles, devices...)
    """
    targetClass = HomeAutomationManager
    setTargetMethods = ["set_target_from_instance", "set_target_from_homeAutomationManager"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetManagerName": "managerName",
        "targetManagerIsOpen": "managerIsOpen"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetManagerName": "",
        "targetManagerIsOpen": False
    }
    corruptedAttributes = ["_id", "_managerName"]

    def build_source(self):
        return HomeAutomationManager(**SOURCE_VALUES, managerName="home")

    def get_refused_sources(self):
        return [MainClass(id=666), ElementStorage(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        manager = HomeAutomationManager(managerName="home", readOnly=False)
        yield "manager not opened", manager, {"targetManagerName": "home", "targetManagerIsOpen": False}

        assert manager.open(ElementStorage()) == True
        yield "manager opened", manager, {"targetManagerName": "home", "targetManagerIsOpen": True}

    def get_secret_sources(self, directory: str):
        yield HomeAutomationManager(**SOURCE_VALUES, logFilePath="valeur-secrete.log", extraData={"token": "jeton-secret"})


"""monitors"""
class MonitorTarget(MainClassTarget):
    """
        target: a monitor, mother of all the targets which are monitors

            monitorValues: values of the source, different from the default values
    """
    targetClass = Monitor
    setTargetMethods = ["set_target_from_instance", "set_target_from_monitor"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetMonitorName": "monitorName",
        "targetMonitorInterval": "monitorInterval",
        "targetMonitorIsRunning": "monitorIsRunning"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetMonitorName": "",
        "targetMonitorInterval": 0.0,
        "targetMonitorIsRunning": False
    }
    corruptedAttributes = ["_id", "_monitorName"]
    monitorValues = {"monitorName": "test monitor", "monitorInterval": 60}

    def build_source(self):
        return self.targetClass(**SOURCE_VALUES, **self.monitorValues)

    def get_refused_sources(self):
        refusedSources = [MainClass(id=666), Process(id=666), *MainClassTarget.get_refused_sources(self)]

        # an event of a specific monitor refuse the other monitors
        if self.targetClass != Monitor:
            refusedSources.append(Monitor(id=666))

        return refusedSources

    def get_real_sources(self, directory: str):
        monitor = self.build_source()
        yield "monitor not started", monitor, {"targetMonitorName": "test monitor", "targetMonitorInterval": 60.0, "targetMonitorIsRunning": False}

        try:
            assert monitor.start() == True
            yield "monitor started", monitor, {"targetMonitorIsRunning": True}
        finally:
            assert monitor.stop() == True

        yield "monitor stopped", monitor, {"targetMonitorIsRunning": False}


class ProcessMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches programs
    """
    targetClass = ProcessMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorProcessCount": "monitorProcessCount",
        "targetMonitorRunningProcessCount": "monitorRunningProcessCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorProcessCount": 0,
        "targetMonitorRunningProcessCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # one program never started, and the program which executes the tests: it is always in progress
        monitor.add_process("not started", Process(readOnly=False))
        monitor.add_process("tests", Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False))

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor.add_process("secret", Process(processCommand=[*WAITING_COMMAND, "valeur-secrete", "--token=jeton-secret"], readOnly=False))
        yield monitor


class ApplicationMonitorTarget(ProcessMonitorTarget):
    """
        target: a monitor which watches the applications of the user
    """
    targetClass = ApplicationMonitor

    def get_refused_sources(self):
        return [ProcessMonitor(id=666), *ProcessMonitorTarget.get_refused_sources(self)]

    def get_secret_sources(self, directory: str):
        yield ApplicationMonitor(**SOURCE_VALUES, monitorName="test monitor", applicationsDirectory="valeur-secrete/jeton-secret")

        yield from ProcessMonitorTarget.get_secret_sources(self, directory)


class SystemMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the computer
    """
    targetClass = SystemMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorAlertCount": "monitorAlertCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorAlertCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # alert of a mod: the state of the computer which executes the tests does not change it
        monitor.start_alert("test alert", Event(event="test alert"))

        return monitor

    def get_secret_sources(self, directory: str):
        # the alerts can contain some secrets of a mod
        monitor = MonitorTarget.build_source(self)
        monitor.start_alert("valeur-secrete", Event(event="jeton-secret", readOnly=False))
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class ModMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the mods of the user
    """
    targetClass = ModMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorModCount": "monitorModCount",
        "targetMonitorEnabledModCount": "monitorEnabledModCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorModCount": 0,
        "targetMonitorEnabledModCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # two known mods, one is enabled: their files are not needed by the events
        manager = ModManager(readOnly=False)
        manager.add_mod(Mod(modName="weather", readOnly=False))
        manager.add_mod(Mod(modName="garden", readOnly=False))
        manager._loadedMods["weather"] = manager.get_mod("weather")
        assert monitor.set_mod_manager(manager) == True

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        manager = ModManager(modsDirectory="valeur-secrete", readOnly=False)
        manager.add_mod(Mod(modName="jeton-secret", modDescription="compte-secret", readOnly=False))
        monitor.set_mod_manager(manager)
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class EventMonitorTarget(MonitorTarget):
    """
        target: a monitor which follows the events of the other classes
    """
    targetClass = EventMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorEventCount": "monitorEventCount",
        "targetMonitorAlertCount": "monitorAlertCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorEventCount": 0,
        "targetMonitorAlertCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # two received events, one alert
        assert monitor.receive_event(Event()) and monitor.receive_event(Event())
        monitor.update_alert("repeatedError", "test alert", True)

        return monitor

    def get_secret_sources(self, directory: str):
        # the received events can contain some secrets
        monitor = MonitorTarget.build_source(self)
        monitor.receive_event(Event(event="valeur-secrete", subEvent="jeton-secret", extraData={"password": "compte-secret"}))
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class DomicileMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the domiciles
    """
    targetClass = DomicileMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorDomicileCount": "monitorDomicileCount",
        "targetMonitorPlaceCount": "monitorPlaceCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorDomicileCount": 0,
        "targetMonitorPlaceCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: a domicile with two places
        domicile = Domicile(domicileName="Maison", domicilePlaces=[Room(placeName="Salon"), Exterior(placeName="Jardin")])
        monitor._watchedDomiciles = {domicile.domicileId: domicile}

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        domicile = Domicile(domicileName="valeur-secrete", description="jeton-secret")
        monitor._watchedDomiciles = {domicile.domicileId: domicile}
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class PlaceMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the places
    """
    targetClass = PlaceMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorSensorCount": "monitorSensorCount",
        "targetMonitorPlaceCount": "monitorPlaceCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorSensorCount": 0,
        "targetMonitorPlaceCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: a place with two sensors
        monitor._watchedPlaces = {"salon": {"place": Room(placeName="Salon"), "sensorsCount": 2}}

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor._watchedPlaces = {"salon": {"place": Room(placeName="valeur-secrete", description="jeton-secret"), "sensorsCount": 1}}
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class MeasureMonitorTarget(MonitorTarget):
    """
        target: a monitor which records the measures of the sensors
    """
    targetClass = MeasureMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorSensorCount": "monitorSensorCount",
        "targetMonitorMeasureCount": "monitorMeasureCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorSensorCount": 0,
        "targetMonitorMeasureCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: two sensors, three measures
        monitor._sensorCount = 2
        monitor._measureCount = 3

        return monitor


class UserMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the accounts of the users
    """
    targetClass = UserMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorUserCount": "monitorUserCount",
        "targetMonitorConnectedUserCount": "monitorConnectedUserCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorUserCount": 0,
        "targetMonitorConnectedUserCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: two accounts, one is connected
        monitor._watchedUsers = {"tetrew": User(userName="tetrew"), "lea": User(userName="lea")}
        monitor._watchedSessions = {"fingerprint": UserSession(userName="tetrew")}

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor._watchedUsers = {"jeton-secret": User(userName="jeton-secret", userPasswordHash=USER_PASSWORD_HASH)}
        monitor._watchedSessions = {"valeur-secrete": UserSession(userName="jeton-secret", userSessionToken="valeur-secrete", userAddress="compte-secret")}
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class ProgrammedTaskMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the programmed tasks
    """
    targetClass = ProgrammedTaskMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorProgrammedTaskCount": "monitorProgrammedTaskCount",
        "targetMonitorProblemCount": "monitorProblemCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorProgrammedTaskCount": 0,
        "targetMonitorProblemCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: two tasks, one has a problem
        monitor._watchedTasksCount = 2
        monitor._problems = {"shutters": "late"}

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor._problems = {"jeton-secret": "late"}
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class ScenarioMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the scenarios
    """
    targetClass = ScenarioMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorScenarioCount": "monitorScenarioCount",
        "targetMonitorProblemCount": "monitorProblemCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorScenarioCount": 0,
        "targetMonitorProblemCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: two scenarios, one has a problem
        monitor._watchedScenariosCount = 2
        monitor._problems = {"shutters": "failed"}

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor._problems = {"jeton-secret": "failed"}
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


class NetworkMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the computers of the network
    """
    targetClass = NetworkMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorHostCount": "monitorHostCount",
        "targetMonitorReachableHostCount": "monitorReachableHostCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorHostCount": 0,
        "targetMonitorReachableHostCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # the answers are chosen by the tests: the network is never used
        monitor.ask_host = lambda host: {"state": {"nas": "connected", "box": "timeout"}[host.hostName], "responseTime": 0.01}
        monitor.add_host("nas", "192.0.2.1", 445)
        monitor.add_host("box", "192.0.2.2", 80)
        monitor.check()

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor.add_host("nas", "valeur-secrete.jeton-secret", 445)
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)


"""files"""
class FileTarget(MainClassTarget):
    """
        target: a file, mother of all the targets which are files

            fileName: name of the file created by the tests
            content: content of the file created by the tests
    """
    targetClass = File
    setTargetMethods = ["set_target_from_instance", "set_target_from_file"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetFilePath": "filePath",
        "targetFileName": "fileName",
        "targetFileSize": "fileSize",
        "targetFileChecksum": "fileChecksum"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetFilePath": "",
        "targetFileName": "",
        "targetFileSize": -1,
        "targetFileChecksum": ""
    }
    corruptedAttributes = ["_id", "_fileName"]
    fileName = "données été.txt"

    def build_source(self):
        return self.targetClass(**SOURCE_VALUES, filePath=__file__)

    def get_refused_sources(self):
        refusedSources = [MainClass(id=666), *MainClassTarget.get_refused_sources(self)]

        # an event of a specific kind of file refuse the more simple files
        for mother in self.targetClass.__mro__[1:]:
            if issubclass(mother, File):
                refusedSources.append(mother(id=666, filePath=__file__))

        return refusedSources

    def write_steps(self, directory: str, steps: list, **fileValues):
        """
            method used for write several contents in the same file, the instance is refreshed at each step

                return:
                    generator of (content, instance, awaited values)
        """
        filePath = str(Path(directory) / self.fileName)
        targetFile = self.targetClass(filePath=filePath, readOnly=False, **fileValues)

        for content, awaitedValues in steps:
            assert BytesFileTool.write_bytes_file(filePath, content) == True
            assert targetFile.refresh() == True
            yield content, targetFile, {**awaitedValues, "targetFilePath": filePath, "targetFileSize": len(content)}

    def get_real_sources(self, directory: str):
        notFoundFile = self.targetClass(filePath=str(Path(directory) / f"absent-{self.fileName}"))
        yield "file not found", notFoundFile, {"targetFileSize": -1, "targetFileChecksum": ""}

        yield from self.write_steps(directory, [(b"12345", {}), (b"", {})])

    def get_secret_sources(self, directory: str):
        filePath = str(Path(directory) / self.fileName)

        for content in [
            b"\x89PNG\r\n\x1a\n\x00valeur-secrete\x00jeton-secret",
            b'{"password": "valeur-secrete", "nested": {"token": "jeton-secret"}}'
        ]:
            assert BytesFileTool.write_bytes_file(filePath, content) == True
            yield self.targetClass(filePath=filePath)


class JsonFileTarget(FileTarget):
    """
        target: a json file
    """
    targetClass = JsonFile
    targetAttributes = {
        **FileTarget.targetAttributes,
        "targetJsonIsValid": "jsonIsValid",
        "targetJsonRootType": "jsonRootType",
        "targetJsonLength": "jsonLength"
    }
    defaultValues = {
        **FileTarget.defaultValues,
        "targetJsonIsValid": False,
        "targetJsonRootType": "",
        "targetJsonLength": -1
    }
    corruptedAttributes = ["_id", "_fileName", "_jsonRootType"]
    fileName = "réglages été.json"

    def get_real_sources(self, directory: str):
        yield from FileTarget.get_real_sources(self, directory)

        yield from self.write_steps(directory, [
            ('{"nom": "été", "niveau": 3}'.encode(BYTES_ENCODING), {"targetJsonIsValid": True, "targetJsonRootType": "object", "targetJsonLength": 2}),
            (b'{"nom": ', {"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1}),
            (b'[1, 2, 3]', {"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 3}),
            (b'null', {"targetJsonIsValid": True, "targetJsonRootType": "null", "targetJsonLength": -1})
        ])


class BytesFileTarget(FileTarget):
    """
        target: a bytes file
    """
    targetClass = BytesFile
    targetAttributes = {
        **FileTarget.targetAttributes,
        "targetBytesIsAnalyzed": "bytesIsAnalyzed",
        "targetBytesFormat": "bytesFormat",
        "targetBytesIsBinary": "bytesIsBinary"
    }
    defaultValues = {
        **FileTarget.defaultValues,
        "targetBytesIsAnalyzed": False,
        "targetBytesFormat": "",
        "targetBytesIsBinary": False
    }
    corruptedAttributes = ["_id", "_fileName", "_bytesFormat"]
    fileName = "données été.bin"

    def get_real_sources(self, directory: str):
        notFoundFile = self.targetClass(filePath=str(Path(directory) / f"absent-{self.fileName}"))
        yield "file not found", notFoundFile, {"targetFileSize": -1, "targetFileChecksum": "", "targetBytesIsAnalyzed": False}

        yield from self.write_steps(directory, [
            (PNG_CONTENT, {"targetBytesIsAnalyzed": True, "targetBytesFormat": "png", "targetBytesIsBinary": True}),
            ("été".encode(BYTES_ENCODING), {"targetBytesIsAnalyzed": True, "targetBytesFormat": "", "targetBytesIsBinary": False}),
            (b"", {"targetBytesIsAnalyzed": True, "targetBytesFormat": "", "targetBytesIsBinary": False}),
            (b"%PDF-1.7", {"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True})
        ])


class EncryptedFileTarget(FileTarget):
    """
        target: an encrypted file
    """
    targetClass = EncryptedFile
    targetAttributes = {
        **FileTarget.targetAttributes,
        "targetEncryptedIsAnalyzed": "encryptedIsAnalyzed",
        "targetEncryptedFormat": "encryptedFormat",
        "targetEncryptedIsValid": "encryptedIsValid"
    }
    defaultValues = {
        **FileTarget.defaultValues,
        "targetEncryptedIsAnalyzed": False,
        "targetEncryptedFormat": "",
        "targetEncryptedIsValid": False
    }
    corruptedAttributes = ["_id", "_fileName", "_encryptedFormat"]
    fileName = "données été.sen"

    def get_real_sources(self, directory: str):
        notFoundFile = self.targetClass(filePath=str(Path(directory) / f"absent-{self.fileName}"))
        yield "file not found", notFoundFile, {"targetFileSize": -1, "targetFileChecksum": "", "targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "", "targetEncryptedIsValid": False}

        yield from self.write_steps(directory, [
            (EncryptionTool.encrypt_data(PNG_CONTENT, FILE_SECRET_KEY), {"targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "SEN1", "targetEncryptedIsValid": True}),
            (b"SEN1 cut", {"targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "SEN1", "targetEncryptedIsValid": False}),
            (PNG_CONTENT, {"targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "", "targetEncryptedIsValid": False}),
            (b"", {"targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "", "targetEncryptedIsValid": False})
        ])

        encryptedFile = self.targetClass(filePath=str(Path(directory) / f"chiffré-{self.fileName}"), readOnly=False)
        assert encryptedFile.write_content(PNG_CONTENT, FILE_SECRET_KEY) == True
        yield "decrypted file", encryptedFile, {"targetEncryptedIsAnalyzed": True, "targetEncryptedFormat": "SEN1", "targetEncryptedIsValid": True}

        assert encryptedFile.analyze("another secret key of 32 characters or more") == False
        yield "bad secret key", encryptedFile, {"targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "SEN1", "targetEncryptedIsValid": True}

    def get_secret_sources(self, directory: str):
        encryptedFile = self.targetClass(filePath=str(Path(directory) / self.fileName), readOnly=False)
        assert encryptedFile.write_content(b'{"password": "valeur-secrete", "nested": {"token": "jeton-secret"}}', FILE_SECRET_KEY) == True
        yield encryptedFile


class SecretKeyFileTarget(FileTarget):
    """
        target: a file which contains a secret key
    """
    targetClass = SecretKeyFile
    targetAttributes = {
        **FileTarget.targetAttributes,
        "targetSecretKeyIsValid": "secretKeyIsValid",
        "targetSecretKeyFingerprint": "secretKeyFingerprint",
        "targetSecretKeyFileIsProtected": "secretKeyFileIsProtected"
    }
    defaultValues = {
        **FileTarget.defaultValues,
        "targetSecretKeyIsValid": False,
        "targetSecretKeyFingerprint": "",
        "targetSecretKeyFileIsProtected": False
    }
    corruptedAttributes = ["_id", "_fileName", "_secretKeyFingerprint"]
    fileName = "clé été.key"

    def get_real_sources(self, directory: str):
        fingerprint = SecretKeyTool.get_secret_key_fingerprint(FILE_SECRET_KEY)
        filePath = str(Path(directory) / f"créée-{self.fileName}")
        secretKeyFile = SecretKeyFile(filePath=filePath, readOnly=False)
        yield "file not found", secretKeyFile, {"targetFileSize": -1, "targetFileChecksum": "", "targetSecretKeyIsValid": False, "targetSecretKeyFingerprint": "", "targetSecretKeyFileIsProtected": False}

        assert secretKeyFile.write_secret_key(SecretKey(secretKeyValue=FILE_SECRET_KEY)) == True
        yield "secret key saved", secretKeyFile, {"targetFileChecksum": "", "targetSecretKeyIsValid": True, "targetSecretKeyFingerprint": fingerprint, "targetSecretKeyFileIsProtected": True}

        yield from self.write_steps(directory, [
            (FILE_SECRET_KEY.encode(BYTES_ENCODING), {"targetFileChecksum": "", "targetSecretKeyIsValid": True, "targetSecretKeyFingerprint": fingerprint}),
            (b"too short", {"targetFileChecksum": "", "targetSecretKeyIsValid": False, "targetSecretKeyFingerprint": ""})
        ])

    def get_secret_sources(self, directory: str):
        secretKeyFile = SecretKeyFile(filePath=str(Path(directory) / self.fileName), readOnly=False)
        assert secretKeyFile.write_secret_key(SecretKey(secretKeyValue=FILE_SECRET_KEY)) == True
        yield secretKeyFile


"""config files"""
class ConfigFileTarget(FileTarget):
    """
        target: a config file, mother of all the targets which are config files
    """
    targetClass = ConfigFile
    targetAttributes = {
        **FileTarget.targetAttributes,
        "targetConfigIsValid": "configIsValid",
        "targetConfigFormat": "configFormat",
        "targetConfigIsComplete": "configIsComplete"
    }
    defaultValues = {
        **FileTarget.defaultValues,
        "targetConfigIsValid": False,
        "targetConfigFormat": "",
        "targetConfigIsComplete": False
    }
    corruptedAttributes = ["_id", "_fileName", "_configFormat"]
    fileName = "réglages été.json"
    configFormat = "json"

    def get_real_sources(self, directory: str):
        yield from FileTarget.get_real_sources(self, directory)

        for content, isValid, isComplete in [
            ('{"niveau": 3}', True, False),
            ('{"nom": "été", "niveau": 3}', True, True),
            ('["nom"]', False, False),
            ('{"nom": ', False, False)
        ]:
            yield from self.write_steps(directory, [
                (content.encode(BYTES_ENCODING), {
                    "targetConfigIsValid": isValid,
                    "targetConfigFormat": self.configFormat,
                    "targetConfigIsComplete": isComplete
                })
            ], configRequiredKeys=["nom"])

        # a basic config file can have several formats
        if self.targetClass == ConfigFile:
            for fileName, content, configFormat, isValid, isComplete in [
                ("réglages été.ini", "[nom]\nvaleur = été\n", "ini", True, True),
                ("réglages été.toml", "nom = ", "toml", False, False),
                (".env", "NOM=été\n", "env", True, False),
                ("réglages été.yaml", "nom: été\n", "yaml", False, False)
            ]:
                filePath = str(Path(directory) / fileName)
                assert BytesFileTool.write_bytes_file(filePath, content.encode(BYTES_ENCODING)) == True
                yield fileName, ConfigFile(filePath=filePath, configRequiredKeys=["nom"]), {
                    "targetConfigIsValid": isValid,
                    "targetConfigFormat": configFormat,
                    "targetConfigIsComplete": isComplete
                }

    def get_secret_sources(self, directory: str):
        yield from FileTarget.get_secret_sources(self, directory)

        if self.targetClass == ConfigFile:
            for fileName, content in [
                (".env", b"PASSWORD=valeur-secrete\nTOKEN='jeton-secret'\n"),
                ("secrets.ini", b"[PASSWORD]\nvalue = valeur-secrete\n[TOKEN]\njeton-secret\n"),
                ("secrets.toml", b'PASSWORD = "valeur-secrete"\nTOKEN = ["jeton-secret"]\n')
            ]:
                filePath = str(Path(directory) / fileName)
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                yield ConfigFile(filePath=filePath, configRequiredKeys=["PASSWORD", "TOKEN"])


class JsonConfigFileTarget(JsonFileTarget, ConfigFileTarget):
    """
        target: a json config file
    """
    targetClass = JsonConfigFile
    targetAttributes = {**JsonFileTarget.targetAttributes, **ConfigFileTarget.targetAttributes}
    defaultValues = {**JsonFileTarget.defaultValues, **ConfigFileTarget.defaultValues}
    corruptedAttributes = ["_id", "_fileName", "_jsonRootType", "_configFormat"]

    def get_real_sources(self, directory: str):
        yield from JsonFileTarget.get_real_sources(self, directory)
        yield from ConfigFileTarget.get_real_sources(self, directory)


class BytesConfigFileTarget(BytesFileTarget, ConfigFileTarget):
    """
        target: a bytes config file
    """
    targetClass = BytesConfigFile
    targetAttributes = {**BytesFileTarget.targetAttributes, **ConfigFileTarget.targetAttributes}
    defaultValues = {**BytesFileTarget.defaultValues, **ConfigFileTarget.defaultValues}
    corruptedAttributes = ["_id", "_fileName", "_bytesFormat", "_configFormat"]
    configFormat = "bytes"

    def get_real_sources(self, directory: str):
        yield from BytesFileTarget.get_real_sources(self, directory)
        yield from ConfigFileTarget.get_real_sources(self, directory)


class EncryptedConfigFileTarget(EncryptedFileTarget, ConfigFileTarget):
    """
        target: an encrypted config file
    """
    targetClass = EncryptedConfigFile
    targetAttributes = {**EncryptedFileTarget.targetAttributes, **ConfigFileTarget.targetAttributes}
    defaultValues = {**EncryptedFileTarget.defaultValues, **ConfigFileTarget.defaultValues}
    corruptedAttributes = ["_id", "_fileName", "_encryptedFormat", "_configFormat"]

    def get_real_sources(self, directory: str):
        yield from EncryptedFileTarget.get_real_sources(self, directory)

        configFile = EncryptedConfigFile(filePath=str(Path(directory) / f"réglages-{self.fileName}"), configRequiredKeys=["nom"], readOnly=False)

        for config, isComplete in [({"niveau": 3}, False), ({"nom": "été", "niveau": 3}, True)]:
            assert configFile.write_config(config, FILE_SECRET_KEY) == True
            yield "decrypted config", configFile, {"targetEncryptedIsAnalyzed": True, "targetConfigIsValid": True, "targetConfigFormat": "encrypted", "targetConfigIsComplete": isComplete}

        # the content is decrypted, but it is not a config
        assert configFile.write_content(b'["nom"]', FILE_SECRET_KEY) == True
        yield "decrypted content", configFile, {"targetEncryptedIsAnalyzed": True, "targetConfigIsValid": False, "targetConfigFormat": "encrypted", "targetConfigIsComplete": False}


"""log files"""
class LogFileTarget(FileTarget):
    """
        target: a log file, mother of all the targets which are log files
    """
    targetClass = LogFile
    targetAttributes = {
        **FileTarget.targetAttributes,
        "targetLogIsValid": "logIsValid",
        "targetLogEntryCount": "logEntryCount",
        "targetLogDamagedLineCount": "logDamagedLineCount"
    }
    defaultValues = {
        **FileTarget.defaultValues,
        "targetLogIsValid": False,
        "targetLogEntryCount": -1,
        "targetLogDamagedLineCount": -1
    }
    corruptedAttributes = ["_id", "_fileName", "_logEntryCount"]
    fileName = "journal été.log"

    def append_log_entry(self, filePath: str, message: str):
        assert LogFileTool.append_log_entry(filePath, message, level="ERROR", sourceName="compte-secret") == True

    def get_real_sources(self, directory: str):
        filePath = str(Path(directory) / self.fileName)
        targetFile = self.targetClass(filePath=filePath, readOnly=False)
        yield "file not found", targetFile, {
            "targetFileSize": -1, "targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1
        }

        for entryCount in (1, 2):
            self.append_log_entry(filePath, "démarrage réussi")
            assert targetFile.refresh() == True
            yield f"{entryCount} entry", targetFile, {
                "targetLogIsValid": True, "targetLogEntryCount": entryCount, "targetLogDamagedLineCount": 0
            }

        assert FileTool.append_file(filePath, "ligne abîmée\n") == True
        assert targetFile.refresh() == True
        yield "damaged line", targetFile, {
            "targetLogIsValid": False, "targetLogEntryCount": 2, "targetLogDamagedLineCount": 1
        }

        targetFile.includeChecksum = False
        assert targetFile.refresh() == True
        yield "log not analyzed", targetFile, {
            "targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1
        }

    def get_secret_sources(self, directory: str):
        filePath = str(Path(directory) / self.fileName)
        self.append_log_entry(filePath, "password: valeur-secrete")
        assert FileTool.append_file(filePath, "jeton-secret\n") == True
        yield self.targetClass(filePath=filePath)


class JsonLogFileTarget(JsonFileTarget, LogFileTarget):
    """
        target: a json log file (one json by line)
    """
    targetClass = JsonLogFile
    targetAttributes = {**JsonFileTarget.targetAttributes, **LogFileTarget.targetAttributes}
    defaultValues = {**JsonFileTarget.defaultValues, **LogFileTarget.defaultValues}
    corruptedAttributes = ["_id", "_fileName", "_jsonRootType", "_logEntryCount"]
    fileName = "journal été.log"
    get_secret_sources = LogFileTarget.get_secret_sources

    def append_log_entry(self, filePath: str, message: str):
        assert JsonLogFileTool.append_log_entry(filePath, message, level="ERROR", sourceName="compte-secret") == True

    def get_real_sources(self, directory: str):
        yield from LogFileTarget.get_real_sources(self, directory)

        validFilePath = str(Path(directory) / "valid.log")
        self.append_log_entry(validFilePath, "démarrage")
        validContent = BytesFileTool.read_bytes_file(validFilePath)

        yield from self.write_steps(directory, [
            (validContent, {"targetJsonIsValid": True, "targetJsonRootType": "lines", "targetJsonLength": 1}),
            (validContent + b'{"level": \n', {"targetJsonIsValid": False, "targetJsonRootType": "lines", "targetJsonLength": 1}),
            (validContent + validContent, {"targetJsonIsValid": True, "targetJsonRootType": "lines", "targetJsonLength": 2}),
            (b"", {"targetJsonIsValid": True, "targetJsonRootType": "lines", "targetJsonLength": 0})
        ])


class BytesLogFileTarget(BytesFileTarget, LogFileTarget):
    """
        target: a bytes log file
    """
    targetClass = BytesLogFile
    targetAttributes = {**BytesFileTarget.targetAttributes, **LogFileTarget.targetAttributes}
    defaultValues = {**BytesFileTarget.defaultValues, **LogFileTarget.defaultValues}
    corruptedAttributes = ["_id", "_fileName", "_bytesFormat", "_logEntryCount"]
    fileName = "journal été.log"
    get_secret_sources = LogFileTarget.get_secret_sources

    def append_log_entry(self, filePath: str, message: str):
        assert BytesLogFileTool.append_log_entry(filePath, message.encode(BYTES_ENCODING), level="ERROR", sourceName="compte-secret") == True

    def get_real_sources(self, directory: str):
        yield from LogFileTarget.get_real_sources(self, directory)
        yield from BytesFileTarget.get_real_sources(self, directory)


class EncryptedLogFileTarget(EncryptedFileTarget, LogFileTarget):
    """
        target: an encrypted log file
    """
    targetClass = EncryptedLogFile
    targetAttributes = {**EncryptedFileTarget.targetAttributes, **LogFileTarget.targetAttributes}
    defaultValues = {**EncryptedFileTarget.defaultValues, **LogFileTarget.defaultValues}
    corruptedAttributes = ["_id", "_fileName", "_encryptedFormat", "_logEntryCount"]
    fileName = "journal été.log"

    def get_real_sources(self, directory: str):
        filePath = str(Path(directory) / self.fileName)
        logFile = EncryptedLogFile(filePath=filePath, readOnly=False)
        yield "file not found", logFile, {"targetFileSize": -1, "targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "", "targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1}

        for entryCount in (1, 2):
            assert logFile.append_log_entry("démarrage réussi", FILE_SECRET_KEY, level="ERROR") == True
            assert logFile.analyze(FILE_SECRET_KEY) == True
            yield f"{entryCount} entry", logFile, {"targetEncryptedIsAnalyzed": True, "targetEncryptedFormat": "SEN1", "targetEncryptedIsValid": True, "targetLogIsValid": True, "targetLogEntryCount": entryCount, "targetLogDamagedLineCount": 0}

        assert FileTool.append_file(filePath, "ligne abîmée\n") == True
        assert logFile.analyze(FILE_SECRET_KEY) == True
        yield "damaged line", logFile, {"targetEncryptedIsAnalyzed": True, "targetLogIsValid": False, "targetLogEntryCount": 2, "targetLogDamagedLineCount": 1}

        assert logFile.refresh() == True
        yield "log not decrypted", logFile, {"targetEncryptedIsAnalyzed": False, "targetEncryptedFormat": "SEN1", "targetEncryptedIsValid": True, "targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1}

    def get_secret_sources(self, directory: str):
        logFile = EncryptedLogFile(filePath=str(Path(directory) / self.fileName), readOnly=False)
        assert logFile.append_log_entry("password: valeur-secrete, jeton-secret", FILE_SECRET_KEY, sourceName="compte-secret") == True
        assert logFile.analyze(FILE_SECRET_KEY) == True
        yield logFile


"""systems"""
class SystemTarget(MainClassTarget):
    """
        target: a system (a computer)
    """
    targetClass = System
    setTargetMethods = ["set_target_from_instance", "set_target_from_system"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetSystemName": "systemName",
        "targetSystemMachine": "systemMachine"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetSystemName": "",
        "targetSystemMachine": "",
        "targetSystemComponentCount": 0
    }
    corruptedAttributes = ["_id", "_systemName"]

    def build_source(self):
        return System(
            **SOURCE_VALUES, systemName="office-computer", systemMachine="AMD64",
            systemComponents={"processor": Processor(componentName="test processor")}
        )

    def get_awaited_values(self, source):
        return {**MainClassTarget.get_awaited_values(self, source), "targetSystemComponentCount": len(source.systemComponents)}

    def get_refused_sources(self):
        return [MainClass(id=666), SystemComponent(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_secret_sources(self, directory: str):
        source = self.build_source()
        source.systemIp = "198.51.100.7"
        source.systemMacAddress = "02:00:00:aa:bb:01"
        yield source


class SystemComponentTarget(MainClassTarget):
    """
        target: a component of a system, mother of all the targets which are components

            componentValues: values of the source, different from the default values
    """
    targetClass = SystemComponent
    setTargetMethods = ["set_target_from_instance", "set_target_from_component"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetComponentName": "componentName",
        "targetComponentType": "componentType",
        "targetSystemId": "systemId"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetComponentName": "",
        "targetComponentType": "",
        "targetSystemId": 0
    }
    corruptedAttributes = ["_id", "_componentName"]
    componentValues = {"componentName": "test card", "componentType": "graphicCard"}

    def build_source(self):
        return self.targetClass(**SOURCE_VALUES, **self.componentValues, systemId=7)

    def get_refused_sources(self):
        refusedSources = [MainClass(id=666), System(id=666), Folder(id=666), *MainClassTarget.get_refused_sources(self)]

        # an event of a specific component refuse the other components
        if self.targetClass != SystemComponent:
            refusedSources.append(SystemComponent(id=666))

        return refusedSources


class OperatingSystemTarget(SystemComponentTarget):
    """
        target: an operating system
    """
    targetClass = OperatingSystem
    targetAttributes = {
        **SystemComponentTarget.targetAttributes,
        "targetOperatingSystemRelease": "operatingSystemRelease",
        "targetOperatingSystemVersion": "operatingSystemVersion"
    }
    defaultValues = {
        **SystemComponentTarget.defaultValues,
        "targetOperatingSystemRelease": "",
        "targetOperatingSystemVersion": ""
    }
    componentValues = {"componentName": "Windows", "operatingSystemRelease": "11", "operatingSystemVersion": "10.0.26100"}


class ProcessorTarget(SystemComponentTarget):
    """
        target: a processor
    """
    targetClass = Processor
    targetAttributes = {
        **SystemComponentTarget.targetAttributes,
        "targetProcessorCurrentFrequency": "processorCurrentFrequency",
        "targetProcessorUsagePercentage": "processorUsagePercentage"
    }
    defaultValues = {
        **SystemComponentTarget.defaultValues,
        "targetProcessorCurrentFrequency": -1.0,
        "targetProcessorUsagePercentage": -1.0
    }
    componentValues = {"componentName": "test processor", "processorCurrentFrequency": 3600.0, "processorUsagePercentage": 95.5}


class SystemStockageTarget(SystemComponentTarget):
    """
        target: a disk
    """
    targetClass = SystemStockage
    setTargetMethods = ["set_target_from_instance", "set_target_from_component", "set_target_from_folder"]
    targetAttributes = {
        **SystemComponentTarget.targetAttributes,
        **FolderTarget.targetAttributes,
        "targetStockageTotalMemory": "stockageTotalMemory",
        "targetStockageAvailableMemory": "stockageAvailableMemory",
        "targetStockageUsagePercentage": "stockageUsagePercentage"
    }
    defaultValues = {
        **SystemComponentTarget.defaultValues,
        **FolderTarget.defaultValues,
        "targetStockageTotalMemory": -1,
        "targetStockageAvailableMemory": -1,
        "targetStockageUsagePercentage": -1.0
    }
    componentValues = {
        "componentName": "test disk", "folderPath": str(Path(__file__).parent), "includeContent": True,
        "stockageTotalMemory": 1000, "stockageUsedMemory": 950, "stockageAvailableMemory": 50, "stockageUsagePercentage": 95.0
    }


class RamTarget(SystemStockageTarget):
    """
        target: a ram (it have no folder)
    """
    targetClass = Ram
    componentValues = {
        "componentName": "test ram",
        "stockageTotalMemory": 1000, "stockageUsedMemory": 950, "stockageAvailableMemory": 50, "stockageUsagePercentage": 95.0
    }

    def get_refused_sources(self):
        return [SystemStockage(id=666), *SystemStockageTarget.get_refused_sources(self)]


"""home automation device"""
class HomeAutomationDeviceTarget(MainClassTarget):
    """
        target: a device of the domicile
    """
    targetClass = HomeAutomationDevice
    setTargetMethods = ["set_target_from_instance", "set_target_from_homeAutomationDevice"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetHomeAutomationDeviceName": "homeAutomationDeviceName",
        "targetHomeAutomationDeviceRole": "homeAutomationDeviceRole",
        "targetHomeAutomationDeviceDomicileId": "homeAutomationDeviceDomicileId",
        "targetHomeAutomationDevicePlaceId": "homeAutomationDevicePlaceId",
        "targetHomeAutomationDeviceProtocolName": "homeAutomationDeviceProtocolName",
        "targetHomeAutomationDeviceEngineName": "homeAutomationDeviceEngineName",
        "targetHomeAutomationDeviceIsReachable": "homeAutomationDeviceIsReachable"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetHomeAutomationDeviceName": "",
        "targetHomeAutomationDeviceRole": "",
        "targetHomeAutomationDeviceDomicileId": "",
        "targetHomeAutomationDevicePlaceId": "",
        "targetHomeAutomationDeviceProtocolName": "",
        "targetHomeAutomationDeviceEngineName": "",
        "targetHomeAutomationDeviceIsReachable": False
    }
    corruptedAttributes = ["_id", "_homeAutomationDeviceName", "_homeAutomationDeviceAddress"]

    def build_source(self):
        return HomeAutomationDevice(**SOURCE_VALUES, homeAutomationDeviceName="ceiling", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_LIGHTING, homeAutomationDeviceDomicileId="uuid of the domicile", homeAutomationDevicePlaceId="uuid of the kitchen", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceEngineName="engine", homeAutomationDeviceIsReachable=True)

    def get_refused_sources(self):
        return [MainClass(id=666), HomeAutomationDeviceValue(id=666), Host(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        device = HomeAutomationDevice(homeAutomationDeviceName="ceiling", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_LIGHTING, readOnly=False)
        yield "device never seen", device, {"targetHomeAutomationDeviceName": "ceiling", "targetHomeAutomationDeviceIsReachable": False}

        assert device.set_reachable() == True
        yield "device which answers", device, {"targetHomeAutomationDeviceName": "ceiling", "targetHomeAutomationDeviceIsReachable": True}

        device.homeAutomationDeviceRole = HOME_AUTOMATION_ROLE_ALARM
        assert device.set_unreachable() == True
        yield "device which does not answer anymore", device, {"targetHomeAutomationDeviceRole": HOME_AUTOMATION_ROLE_ALARM, "targetHomeAutomationDeviceIsReachable": False}

    def get_secret_sources(self, directory: str):
        value = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="valeur-secrete", homeAutomationDeviceValueIsSecret=True)
        yield HomeAutomationDevice(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, homeAutomationDeviceAddress="198.51.100.7", homeAutomationDeviceValues=[value])


"""protocol device"""
class ProtocolDeviceTarget(MainClassTarget):
    """
        target: what a protocol must know about a device, mother of ZwaveDevice
    """
    targetClass = ProtocolDevice
    setTargetMethods = ["set_target_from_instance", "set_target_from_protocolDevice"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetProtocolDeviceProtocolName": "protocolDeviceProtocolName",
        "targetProtocolDeviceFirmwareVersion": "protocolDeviceFirmwareVersion"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetProtocolDeviceProtocolName": "",
        "targetProtocolDeviceFirmwareVersion": ""
    }
    corruptedAttributes = ["_id", "_protocolDeviceProtocolName", "_protocolDeviceWakeUpInterval"]

    def build_source(self):
        return ProtocolDevice(**SOURCE_VALUES, protocolDeviceProtocolName="wifi", protocolDeviceFirmwareVersion="1.4")

    def get_refused_sources(self):
        return [MainClass(id=666), HomeAutomationDevice(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        # the ProtocolDevice is read from its device, after a save and a load
        device = HomeAutomationDevice(homeAutomationDeviceAddress="12", homeAutomationDeviceProtocolDevice=ZwaveDevice(protocolDeviceFirmwareVersion="2.3"))
        loadedDevice = HomeAutomationDevice.__init_from_bytes__(device.to_bytes())
        yield "ProtocolDevice of a loaded device", loadedDevice.homeAutomationDeviceProtocolDevice, {"targetProtocolDeviceProtocolName": "zwave", "targetProtocolDeviceFirmwareVersion": "2.3"}

    def get_secret_sources(self, directory: str):
        yield ProtocolDevice(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


"""protocol"""
class ProtocolTarget(MainClassTarget):
    """
        target: protocol which speaks to the devices, mother of the protocols of the programs and of the mods
    """
    targetClass = Protocol
    setTargetMethods = ["set_target_from_instance", "set_target_from_protocol"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetProtocolName": "protocolName",
        "targetProtocolStatus": "protocolStatus"
    }
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetProtocolName": "",
        "targetProtocolStatus": ""
    }
    corruptedAttributes = ["_id", "_protocolName", "_logFilePath"]

    def build_source(self):
        return Protocol(**SOURCE_VALUES, protocolName="wifi")

    def get_refused_sources(self):
        return [MainClass(id=666), HomeAutomationDevice(id=666), ProtocolDevice(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        protocol = Protocol(protocolName="zwave", readOnly=False)
        yield "protocol never started", protocol, {"targetProtocolName": "zwave", "targetProtocolStatus": "stopped"}

        # without hardware, the mother can not start
        assert protocol.activate() == True
        assert protocol.start() == False
        yield "protocol which can not start", protocol, {"targetProtocolName": "zwave", "targetProtocolStatus": "stopped"}

    def get_secret_sources(self, directory: str):
        yield Protocol(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"})


"""home automation device value"""
class HomeAutomationDeviceValueTarget(MainClassTarget):
    """
        target: a value of a device (brightness, color, code of a door...)
    """
    targetClass = HomeAutomationDeviceValue
    setTargetMethods = ["set_target_from_instance", "set_target_from_homeAutomationDeviceValue"]
    targetAttributes = {
        **MainClassTarget.targetAttributes,
        "targetHomeAutomationDeviceValueKey": "homeAutomationDeviceValueKey",
        "targetHomeAutomationDeviceValueName": "homeAutomationDeviceValueName",
        "targetHomeAutomationDeviceValueConfirmed": "homeAutomationDeviceValueConfirmed",
        "targetHomeAutomationDeviceValueRequested": "homeAutomationDeviceValueRequested",
        "targetHomeAutomationDeviceValueIsSecret": "homeAutomationDeviceValueIsSecret"
    }
    # the uuid and the name of the device are given by set_device: a value does not know its device
    defaultValues = {
        **MainClassTarget.defaultValues,
        "targetHomeAutomationDeviceValueKey": "",
        "targetHomeAutomationDeviceValueName": "",
        "targetHomeAutomationDeviceValueConfirmed": None,
        "targetHomeAutomationDeviceValueRequested": None,
        "targetHomeAutomationDeviceValueIsSecret": False,
        "targetHomeAutomationDeviceUuid": "",
        "targetHomeAutomationDeviceName": ""
    }
    corruptedAttributes = ["_id", "_homeAutomationDeviceValueKey", "_homeAutomationDeviceValueConfirmed"]

    def build_source(self):
        return HomeAutomationDeviceValue(**SOURCE_VALUES, homeAutomationDeviceValueKey="brightness", homeAutomationDeviceValueName="brightness of the lamp", homeAutomationDeviceValueConfirmed=20, homeAutomationDeviceValueRequested=50, homeAutomationDeviceValueIsWritable=True)

    def get_refused_sources(self):
        return [MainClass(id=666), HomeAutomationDevice(id=666), Host(id=666), *MainClassTarget.get_refused_sources(self)]

    def get_real_sources(self, directory: str):
        value = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceValueIsWritable=True, readOnly=False)
        yield "unknown value", value, {"targetHomeAutomationDeviceValueConfirmed": None, "targetHomeAutomationDeviceValueRequested": None}

        assert value.request_value(50) == True
        yield "value asked", value, {"targetHomeAutomationDeviceValueConfirmed": None, "targetHomeAutomationDeviceValueRequested": 50}

        assert value.confirm_value(50) == True
        yield "value confirmed", value, {"targetHomeAutomationDeviceValueConfirmed": 50, "targetHomeAutomationDeviceValueRequested": None}

    def get_secret_sources(self, directory: str):
        yield HomeAutomationDeviceValue(**SOURCE_VALUES, description="valeur-secrete", extraData={"token": "jeton-secret"}, homeAutomationDeviceValueConfirmed="valeur-secrete", homeAutomationDeviceValueRequested="jeton-secret", homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueIsSecret=True)


class HomeAutomationDeviceMonitorTarget(MonitorTarget):
    """
        target: a monitor which watches the devices of the domicile
    """
    targetClass = HomeAutomationDeviceMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorDeviceCount": "monitorDeviceCount",
        "targetMonitorReachableDeviceCount": "monitorReachableDeviceCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorDeviceCount": 0,
        "targetMonitorReachableDeviceCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: two devices, one answers
        monitor._watchedDevices = {
            "lamp": {"device": HomeAutomationDevice(homeAutomationDeviceName="lamp"), "state": "reachable", "requests": {}},
            "relay": {"device": HomeAutomationDevice(homeAutomationDeviceName="relay"), "state": "unreachable", "requests": {}}
        }

        return monitor

    def get_secret_sources(self, directory: str):
        monitor = MonitorTarget.build_source(self)
        monitor._watchedDevices = {"jeton-secret": {"device": HomeAutomationDevice(homeAutomationDeviceName="compte-secret", homeAutomationDeviceAddress="valeur-secrete"), "state": "reachable", "requests": {}}}
        yield monitor

        yield from MonitorTarget.get_secret_sources(self, directory)

class ProtocolMonitorTarget(MonitorTarget):
    """
        target: a monitor which starts the protocols again
    """
    targetClass = ProtocolMonitor
    targetAttributes = {
        **MonitorTarget.targetAttributes,
        "targetMonitorProtocolCount": "monitorProtocolCount",
        "targetMonitorStartedProtocolCount": "monitorStartedProtocolCount"
    }
    defaultValues = {
        **MonitorTarget.defaultValues,
        "targetMonitorProtocolCount": 0,
        "targetMonitorStartedProtocolCount": 0
    }

    def build_source(self):
        monitor = MonitorTarget.build_source(self)

        # result of a check: two protocols, one is started
        monitor._protocolCount = 2
        monitor._startedProtocolCount = 1

        return monitor
