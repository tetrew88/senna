"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileRegistered
    target = JsonLogFileTarget()
    mothers = (JsonFileRegistered, LogFileRegistered, JsonLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "jsonLogFileStorageEvent",
        "event": "json log file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file registered event",
        "classDescription": "class contained all basic information/functinality of a json log file registered event"
    }
