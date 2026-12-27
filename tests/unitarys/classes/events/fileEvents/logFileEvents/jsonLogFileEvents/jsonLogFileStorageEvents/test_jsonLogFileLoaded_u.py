"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileLoaded
    target = JsonLogFileTarget()
    mothers = (JsonFileLoaded, LogFileLoaded, JsonLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "jsonLogFileStorageEvent",
        "event": "json log file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file loaded event",
        "classDescription": "class contained all basic information/functinality of a json log file loaded event"
    }
