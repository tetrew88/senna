"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileRenamed
    target = JsonLogFileTarget()
    mothers = (JsonFileRenamed, LogFileRenamed, JsonLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "jsonLogFileManipulationEvent",
        "event": "json log file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file renamed event",
        "classDescription": "class contained all basic information/functinality of a json log file renamed event"
    }
