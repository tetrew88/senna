"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileUnregistered
    target = JsonLogFileTarget()
    mothers = (JsonFileUnregistered, LogFileUnregistered, JsonLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "jsonLogFileStorageEvent",
        "event": "json log file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file unregistered event",
        "classDescription": "class contained all basic information/functinality of a json log file unregistered event"
    }
