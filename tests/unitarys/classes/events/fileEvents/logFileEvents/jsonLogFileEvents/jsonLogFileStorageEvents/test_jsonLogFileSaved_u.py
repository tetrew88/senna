"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileSaved
    target = JsonLogFileTarget()
    mothers = (JsonFileSaved, LogFileSaved, JsonLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "jsonLogFileStorageEvent",
        "event": "json log file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file saved event",
        "classDescription": "class contained all basic information/functinality of a json log file saved event"
    }
