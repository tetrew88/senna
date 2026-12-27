"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileManipulationEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileManipulationEvent, LogFileManipulationEvent, JsonLogFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "jsonLogFileManipulationEvent",
        "event": "json log file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file manipulation event",
        "classDescription": "class contained all basic information/functinality of a json log file manipulation event"
    }
