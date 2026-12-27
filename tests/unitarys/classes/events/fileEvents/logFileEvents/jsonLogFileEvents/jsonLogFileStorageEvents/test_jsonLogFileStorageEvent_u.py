"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileStorageEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileStorageEvent, LogFileStorageEvent, JsonLogFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "jsonLogFileStorageEvent",
        "event": "json log file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file storage event",
        "classDescription": "class contained all basic information/functinality of a json log file storage event"
    }
