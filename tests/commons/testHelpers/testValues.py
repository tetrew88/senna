"""
    values used by the common tests of the events and errors

        TEST_VALUES: for each attribute, two good values different from the default values: (first value, second value)
        DEFAULT_VALUES: default values shared by all the events and errors
        BAD_VALUES: for each type, a value of a bad type
"""

TEST_VALUES = {
    # base values: class (MainClass)
    "id": (1, 2),
    "classType": ("testClassType", "otherClassType"),
    "classId": (5, 6),
    "classCode": (16, 32),
    "classLevel": (1, 3),
    "className": ("testClassName", "otherClassName"),
    "classDescription": ("testClassDescription", "otherClassDescription"),
    "description": ("testDescription", "otherDescription"),
    "extraData": ({"zone": {"name": "garage"}}, {"zone": {"name": "garden"}}),
    "tags": (["testTag", "sensor"], ["otherTag"]),
    "sourceName": ("testSource", "otherSource"),
    "timeToLive": (60, 300),
    "priority": (2, 3),
    "isActive": (False, True),
    "instanceVersion": (4, 7),

    # event values
    "eventId": (20, 21),
    "eventType": ("testEventType", "otherEventType"),
    "event": ("test event", "other event"),
    "subEvent": ("testSubEvent", "otherSubEvent"),
    "eventCode": (299, 298),
    "eventLevel": (1, 3),
    "processed": (True, False),

    # target values: class aimed by the event
    "targetId": (42, 43),
    "targetClassUuid": ("target-uuid-1234", "other-target-uuid-5678"),
    "targetClassName": ("TestTarget", "OtherTarget"),
    "targetClassId": (10, 11),
    "targetClassCode": (256, 257),

    # target values: bytes file
    "targetBytesIsAnalyzed": (True, False),
    "targetBytesFormat": ("testTargetBytesFormat", "otherTargetBytesFormat"),
    "targetBytesIsBinary": (True, False),

    # target values: encrypted file
    "targetEncryptedIsAnalyzed": (True, False),
    "targetEncryptedFormat": ("testTargetEncryptedFormat", "otherTargetEncryptedFormat"),
    "targetEncryptedIsValid": (True, False),

    # target values: secret key and secret key file
    "targetSecretKeyFingerprint": ("AAAA-BBBB-CCCC-DDDD", "1111-2222-3333-4444"),
    "targetSecretKeyIsValid": (True, False),
    "targetSecretKeyFileIsProtected": (True, False),

    # target values: user
    "targetUserName": ("testUser", "otherUser"),
    "targetUserCategory": ("SuperUser", "Invited"),

    # target values: programmed task
    "targetProgrammedTaskName": ("testTargetProgrammedTaskName", "otherTargetProgrammedTaskName"),
    "targetProgrammedTaskAction": ("testTargetProgrammedTaskAction", "otherTargetProgrammedTaskAction"),
    "targetProgrammedTaskState": ("running", "crashed"),
    "targetProgrammedTaskNextExecutionDatetimeIsoFormat": ("2026-12-26T21:00:00+00:00", "2026-12-27T21:00:00+00:00"),
    "targetProgrammedTaskManagerName": ("testTargetProgrammedTaskManagerName", "otherTargetProgrammedTaskManagerName"),
    "targetProgrammedTaskManagerTasksCount": (5, 6),
    "targetProgrammedTaskManagerRunningTasksCount": (1, 2),
    "targetProgrammedTaskManagerIsRunning": (True, False),

    # target values: scenario and scenario action
    "targetScenarioName": ("testTargetScenarioName", "otherTargetScenarioName"),
    "targetScenarioActionsCount": (5, 6),
    "targetScenarioState": ("running", "failed"),
    "targetScenarioLastExecutionDatetimeIsoFormat": ("2026-12-26T21:00:00+00:00", "2026-12-27T21:00:00+00:00"),
    "targetScenarioActionName": ("testTargetScenarioActionName", "otherTargetScenarioActionName"),
    "targetScenarioConditionName": ("testTargetScenarioConditionName", "otherTargetScenarioConditionName"),
    "targetScenarioTriggerName": ("testTargetScenarioTriggerName", "otherTargetScenarioTriggerName"),

    # target values: config file
    "targetConfigIsValid": (True, False),
    "targetConfigFormat": ("testTargetConfigFormat", "otherTargetConfigFormat"),
    "targetConfigIsComplete": (True, False),

    # target values: event
    "targetEventId": (501, 701),
    "targetEventType": ("testTargetEventType", "otherTargetEventType"),
    "targetEventName": ("testTargetEventName", "otherTargetEventName"),
    "targetEventCode": (504, 704),

    # target values: file
    "targetFilePath": ("data/report.json", "data/image.png"),
    "targetFileName": ("report.json", "image.png"),
    "targetFileSize": (100, 101),
    "targetFileChecksum": ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"),

    # target values: folder
    "targetFolderPath": ("testTargetFolderPath", "otherTargetFolderPath"),
    "targetFolderName": ("testTargetFolderName", "otherTargetFolderName"),
    "targetFolderSize": (526, 726),
    "targetFolderFileCount": (527, 727),

    # target values: json file
    "targetJsonIsValid": (True, False),
    "targetJsonRootType": ("testTargetJsonRootType", "otherTargetJsonRootType"),
    "targetJsonLength": (519, 719),

    # target values: log file
    "targetLogIsValid": (True, False),
    "targetLogEntryCount": (522, 722),
    "targetLogDamagedLineCount": (523, 723),

    # target values: monitor
    "targetMonitorName": ("testTargetMonitorName", "otherTargetMonitorName"),
    "targetMonitorInterval": (2.5, 30.5),
    "targetMonitorIsRunning": (True, False),
    "targetMonitorProcessCount": (3, 4),
    "targetMonitorRunningProcessCount": (1, 2),
    "targetMonitorAlertCount": (5, 6),
    "targetMonitorHostCount": (3, 4),
    "targetMonitorReachableHostCount": (1, 2),
    "targetMonitorModCount": (3, 4),
    "targetMonitorEnabledModCount": (1, 2),
    "targetMonitorEventCount": (3, 4),
    "targetMonitorUserCount": (3, 4),
    "targetMonitorConnectedUserCount": (1, 2),
    "targetMonitorDeviceCount": (3, 4),
    "targetMonitorReachableDeviceCount": (1, 2),
    "targetMonitorProgrammedTaskCount": (3, 4),
    "targetMonitorScenarioCount": (3, 4),
    "targetMonitorProblemCount": (1, 2),
    "targetRegistryClassesCount": (2800, 2900),
    "targetRegistryModClassesCount": (1, 2),
    "targetRegistryIsLocked": (True, False),
    "targetMessageSender": ("testTargetMessageSender", "otherTargetMessageSender"),
    "targetMessageRecipient": ("testTargetMessageRecipient", "otherTargetMessageRecipient"),
    "targetMessageSubject": ("testTargetMessageSubject", "otherTargetMessageSubject"),
    "targetMessageContentName": ("testTargetMessageContentName", "otherTargetMessageContentName"),
    "targetHostName": ("testTargetHostName", "otherTargetHostName"),
    "targetHostState": ("testTargetHostState", "otherTargetHostState"),
    "targetDomicileName": ("testTargetDomicileName", "otherTargetDomicileName"),
    "targetDomicileStatus": ("occupied", "holiday"),
    "domicileAction": ("testDomicileAction", "otherDomicileAction"),
    "domicileAttributeName": ("domicileStatus", "domicileName"),
    "domicileOldValue": ("testDomicileOldValue", "otherDomicileOldValue"),
    "domicileNewValue": ("testDomicileNewValue", "otherDomicileNewValue"),
    "domicilePlaceId": ("testDomicilePlaceId", "otherDomicilePlaceId"),
    "domicilePlaceName": ("testDomicilePlaceName", "otherDomicilePlaceName"),
    "domicilePlaceType": ("kitchen", "garden"),
    "targetManagerName": ("testTargetManagerName", "otherTargetManagerName"),
    "targetManagerIsOpen": (True, False),
    "homeAutomationManagerAction": ("testHomeAutomationManagerAction", "otherHomeAutomationManagerAction"),
    "elementManagerAction": ("testElementManagerAction", "otherElementManagerAction"),
    "targetStorageName": ("testTargetStorageName", "otherTargetStorageName"),
    "targetStorageIsOpen": (True, False),
    "elementStorageAction": ("testElementStorageAction", "otherElementStorageAction"),
    "targetMonitorDomicileCount": (1, 2),
    "targetMonitorPlaceCount": (7, 9),
    "targetMonitorSensorCount": (3, 5),
    "targetPlaceName": ("testTargetPlaceName", "otherTargetPlaceName"),
    "targetPlaceType": ("bedroom", "garage"),
    "placeAction": ("testPlaceAction", "otherPlaceAction"),
    "placeAttributeName": ("placeType", "placeName"),
    "placeOldValue": ("testPlaceOldValue", "otherPlaceOldValue"),
    "placeNewValue": ("testPlaceNewValue", "otherPlaceNewValue"),
    "targetProtocolDeviceProtocolName": ("zwave", "bluetooth"),
    "targetProtocolDeviceFirmwareVersion": ("1.2", "2.0"),
    "protocolDeviceAction": ("testProtocolDeviceAction", "otherProtocolDeviceAction"),
    "protocolDeviceAttributeName": ("protocolDeviceFirmwareVersion", "protocolDeviceWakeUpInterval"),
    "protocolDeviceOldValue": ("testProtocolDeviceOldValue", "otherProtocolDeviceOldValue"),
    "protocolDeviceNewValue": ("testProtocolDeviceNewValue", "otherProtocolDeviceNewValue"),
    "targetProtocolName": ("zwave", "zigbee"),
    "targetProtocolStatus": ("started", "connectionLost"),
    "protocolAction": ("testProtocolAction", "otherProtocolAction"),
    "protocolAttributeName": ("protocolStatus", "protocolName"),
    "protocolOldValue": ("testProtocolOldValue", "otherProtocolOldValue"),
    "protocolNewValue": ("testProtocolNewValue", "otherProtocolNewValue"),
    "targetApplicationName": ("testTargetApplicationName", "otherTargetApplicationName"),
    "targetApplicationState": ("running", "crashed"),
    "targetModName": ("testTargetModName", "otherTargetModName"),
    "targetModState": ("enabled", "crashed"),
    "targetServerClientName": ("testTargetServerClientName", "otherTargetServerClientName"),
    "targetServerClientIsConnected": (True, False),
    "targetNetworkClientName": ("testTargetNetworkClientName", "otherTargetNetworkClientName"),
    "targetNetworkClientServerName": ("testTargetNetworkClientServerName", "otherTargetNetworkClientServerName"),
    "targetNetworkClientIsConnected": (True, False),
    "targetNetworkClientIsRunning": (True, False),
    "targetNetworkServerName": ("testTargetNetworkServerName", "otherTargetNetworkServerName"),
    "targetNetworkServerPort": (7070, 8080),
    "targetNetworkServerClientsCount": (7, 8),
    "targetNetworkServerIsRunning": (True, False),

    # target values: operating system
    "targetOperatingSystemRelease": ("testTargetOperatingSystemRelease", "otherTargetOperatingSystemRelease"),
    "targetOperatingSystemVersion": ("testTargetOperatingSystemVersion", "otherTargetOperatingSystemVersion"),

    # target values: process
    "targetProcessPid": (4242, 4343),
    "targetProcessName": ("testTargetProcessName", "otherTargetProcessName"),
    "targetProcessStatus": ("testTargetProcessStatus", "otherTargetProcessStatus"),
    "targetProcessStartDatetimeIsoFormat": ("2026-12-26T10:00:00+00:00", "2026-12-27T11:30:00+00:00"),

    # target values: processor
    "targetProcessorCurrentFrequency": (1500.5, 1800.5),
    "targetProcessorUsagePercentage": (12.5, 80.5),

    # target values: stockage and ram
    "targetStockageTotalMemory": (1000, 2000),
    "targetStockageAvailableMemory": (600, 100),
    "targetStockageUsagePercentage": (40.5, 95.5),

    # target values: system
    "targetSystemName": ("testTargetSystemName", "otherTargetSystemName"),
    "targetSystemMachine": ("testTargetSystemMachine", "otherTargetSystemMachine"),
    "targetSystemComponentCount": (530, 730),
    "targetSystemId": (535, 735),

    # target values: system component
    "targetComponentName": ("testTargetComponentName", "otherTargetComponentName"),
    "targetComponentType": ("testTargetComponentType", "otherTargetComponentType"),

    # target values: tool
    "targetToolId": (537, 737),
    "targetToolType": ("testTargetToolType", "otherTargetToolType"),
    "targetToolName": ("testTargetToolName", "otherTargetToolName"),
    "targetToolVersion": ("testTargetToolVersion", "otherTargetToolVersion"),

    # values of the branches (access, state, tags, storage, comparison...)
    "accessorName": ("testAccessor", "otherAccessor"),
    "accessType": ("testAccess", "otherAccess"),
    "isValid": (False, True),
    "comparedId": (50, 51),
    "comparedClassUuid": ("compared-uuid-1234", "other-compared-uuid-5678"),
    "comparedClassName": ("TestCompared", "OtherCompared"),
    "comparedClassId": (18, 19),
    "comparedClassCode": (352, 353),
    "differences": ({"priority": {"old": 1, "new": 3}}, {"classLevel": {"old": 0, "new": 2}}),
    "isEqual": (False, True),
    "cloneId": (99, 98),
    "cloneUuid": ("clone-uuid-1234", "other-clone-uuid-5678"),
    "oldTimeToLive": (61, 62),
    "newTimeToLive": (301, 302),
    "modifiedKeys": (["zone", "level"], ["otherKey"]),
    "metadataField": ("testField", "otherField"),
    "serializationFormat": ("bytes", "dict"),
    "stateName": ("testState", "otherState"),
    "oldState": ("before", "otherBefore"),
    "newState": ("after", "otherAfter"),
    "storageName": ("testStorage", "otherStorage"),
    "storageAction": ("testStorageAction", "otherStorageAction"),
    "targetTag": ("production", "temporary"),
    "tagAction": ("testTagAction", "otherTagAction"),
    "expectedChecksum": ("cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc", "dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd"),
    "actualChecksum": ("eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee", "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"),
    "attributeName": ("testAttribute", "otherAttribute"),
    "expectedType": ("int", "list"),
    "busName": ("testBusName", "otherBusName"),
    "handlerName": ("testHandlerName", "otherHandlerName"),
    "routingAction": ("testRoutingAction", "otherRoutingAction"),
    "routingReason": ("testRoutingReason", "otherRoutingReason"),
    "expectedFormat": ("testExpectedFormat", "otherExpectedFormat"),
    "fileAction": ("testFileAction", "otherFileAction"),
    "destinationPath": ("data/archive/report.json", "data/archive/image.png"),
    "missingKeys": (["first"], ["second"]),
    "expectedRootType": ("testExpectedRootType", "otherExpectedRootType"),
    "folderAction": ("testFolderAction", "otherFolderAction"),
    "filePath": ("testFilePath", "otherFilePath"),
    "folderPath": ("testFolderPath", "otherFolderPath"),
    "messageAction": ("testMessageAction", "otherMessageAction"),
    "monitorAction": ("testMonitorAction", "otherMonitorAction"),

    # values of the programmed tasks
    "scenarioOperation": ("testScenarioOperation", "otherScenarioOperation"),
    "scenarioValue": ("testScenarioValue", "otherScenarioValue"),
    "scenarioDuration": (2.5, 10.5),
    "scenarioFailuresCount": (3, 4),
    "scenarioProblem": ("failed", "blocked"),
    "scenarioActionName": ("testScenarioActionName", "otherScenarioActionName"),
    "scenarioConditionName": ("testScenarioConditionName", "otherScenarioConditionName"),
    "scenarioTriggerName": ("testScenarioTriggerName", "otherScenarioTriggerName"),
    "scenarioActionOperation": ("testScenarioActionOperation", "otherScenarioActionOperation"),
    "scenarioConditionOperation": ("testScenarioConditionOperation", "otherScenarioConditionOperation"),
    "scenarioTriggerOperation": ("testScenarioTriggerOperation", "otherScenarioTriggerOperation"),
    "scenarioActionDuration": (2.5, 10.5),
    "programmedTaskOperation": ("testProgrammedTaskOperation", "otherProgrammedTaskOperation"),
    "programmedTaskValue": ("testProgrammedTaskValue", "otherProgrammedTaskValue"),
    "programmedTaskDuration": (2.5, 10.5),
    "programmedTaskErrorName": ("testProgrammedTaskErrorName", "otherProgrammedTaskErrorName"),
    "programmedTaskMissedDatetimeIsoFormat": ("2026-12-24T21:00:00+00:00", "2026-12-25T21:00:00+00:00"),
    "programmedTaskDelay": (61.5, 90.5),
    "programmedTaskCrashesCount": (3, 4),
    "programmedTaskProblem": ("late", "blocked"),
    "programmedTaskManagerOperation": ("testProgrammedTaskManagerOperation", "otherProgrammedTaskManagerOperation"),

    # alert values: event monitor
    "alertName": ("testAlertName", "otherAlertName"),
    "alertEventName": ("testAlertEventName", "otherAlertEventName"),
    "alertSourceName": ("testAlertSourceName", "otherAlertSourceName"),
    "alertEventCount": (5, 6),
    "networkPort": (5050, 6060),
    "applicationAction": ("testApplicationAction", "otherApplicationAction"),
    "applicationName": ("testApplicationName", "otherApplicationName"),
    "graphicAction": ("testGraphicAction", "otherGraphicAction"),
    "graphicElementName": ("testGraphicElementName", "otherGraphicElementName"),
    "touchGesture": ("testTouchGesture", "otherTouchGesture"),
    "modAction": ("testModAction", "otherModAction"),
    "modName": ("testModName", "otherModName"),
    "modErrorName": ("testModErrorName", "otherModErrorName"),
    "serverClientAction": ("testServerClientAction", "otherServerClientAction"),
    "networkClientAction": ("testNetworkClientAction", "otherNetworkClientAction"),
    "networkServerAction": ("testNetworkServerAction", "otherNetworkServerAction"),
    "networkServerClientName": ("testNetworkServerClientName", "otherNetworkServerClientName"),
    "networkAction": ("testNetworkAction", "otherNetworkAction"),
    "userAction": ("testUserAction", "otherUserAction"),
    "passwordAction": ("testPasswordAction", "otherPasswordAction"),
    "secretKeyAction": ("testSecretKeyAction", "otherSecretKeyAction"),
    "encryptionAction": ("testEncryptionAction", "otherEncryptionAction"),
    "operatingSystemValue": ("testOperatingSystemValue", "otherOperatingSystemValue"),
    "operatingSystemAction": ("testOperatingSystemAction", "otherOperatingSystemAction"),
    "processPid": (4444, 4545),
    "processAction": ("testProcessAction", "otherProcessAction"),
    "registryAction": ("testRegistryAction", "otherRegistryAction"),
    "registryClassName": ("testRegistryClassName", "otherRegistryClassName"),
    "oldProcessPid": (4646, 4747),
    "restartCount": (3, 5),
    "restartPeriod": (60.5, 600.5),
    "exitCode": (3, -9),
    "waitedSeconds": (2.5, 10.5),
    "processorValue": ("testProcessorValue", "otherProcessorValue"),
    "processorAction": ("testProcessorAction", "otherProcessorAction"),
    "ramValue": ("testRamValue", "otherRamValue"),
    "ramAction": ("testRamAction", "otherRamAction"),
    "stockagePath": ("testStockagePath", "otherStockagePath"),
    "stockageAction": ("testStockageAction", "otherStockageAction"),
    "systemValue": ("testSystemValue", "otherSystemValue"),
    "systemAction": ("testSystemAction", "otherSystemAction"),
    "timeValue": ("testTimeValue", "otherTimeValue"),
    "timeAction": ("testTimeAction", "otherTimeAction"),

    # target values: home automation device
    "targetHomeAutomationDeviceName": ("testTargetHomeAutomationDeviceName", "otherTargetHomeAutomationDeviceName"),
    "targetHomeAutomationDeviceRole": ("testTargetHomeAutomationDeviceRole", "otherTargetHomeAutomationDeviceRole"),
    "targetHomeAutomationDeviceDomicileId": ("testTargetHomeAutomationDeviceDomicileId", "otherTargetHomeAutomationDeviceDomicileId"),
    "targetHomeAutomationDevicePlaceId": ("testTargetHomeAutomationDevicePlaceId", "otherTargetHomeAutomationDevicePlaceId"),
    "targetHomeAutomationDeviceProtocolName": ("testTargetHomeAutomationDeviceProtocolName", "otherTargetHomeAutomationDeviceProtocolName"),
    "targetHomeAutomationDeviceEngineName": ("testTargetHomeAutomationDeviceEngineName", "otherTargetHomeAutomationDeviceEngineName"),
    "targetHomeAutomationDeviceIsReachable": (True, False),

    # target values: home automation device value
    "targetHomeAutomationDeviceValueKey": ("testTargetHomeAutomationDeviceValueKey", "otherTargetHomeAutomationDeviceValueKey"),
    "targetHomeAutomationDeviceValueName": ("testTargetHomeAutomationDeviceValueName", "otherTargetHomeAutomationDeviceValueName"),
    "targetHomeAutomationDeviceValueConfirmed": (20, True),
    "targetHomeAutomationDeviceValueRequested": (50.5, "red"),
    "targetHomeAutomationDeviceValueIsSecret": (True, False),
    "targetHomeAutomationDeviceUuid": ("testTargetHomeAutomationDeviceUuid", "otherTargetHomeAutomationDeviceUuid"),

    # home automation operations
    "homeAutomationDeviceAction": ("testHomeAutomationDeviceAction", "otherHomeAutomationDeviceAction"),
    "homeAutomationDeviceValueKey": ("testHomeAutomationDeviceValueKey", "otherHomeAutomationDeviceValueKey"),
    "homeAutomationDeviceValueAction": ("testHomeAutomationDeviceValueAction", "otherHomeAutomationDeviceValueAction"),
    "oldValue": (20, False),
    "newValue": (50.5, "red")
}

# extraData and tags have None in the signature and give an empty dict and an empty list
DEFAULT_VALUES = {
    "id": 0,
    "readOnly": True,
    "classId": 0,
    "classCode": 0,
    "classLevel": 0,
    "sourceName": "senna core",
    "timeToLive": 0,
    "priority": 0,
    "isActive": True,
    "instanceVersion": 1,
    "eventId": 0,
    "subEvent": "",
    "processed": False,
    "extraData": {},
    "tags": []
}

BAD_VALUES = {
    str: 123,
    int: "bad_int",
    float: "bad_float",
    bool: "bad_bool",
    dict: "bad_dict",
    list: "bad_list",
    # content of the value of a device: bool, int, float, str or None
    object: ["bad_content"]
}
