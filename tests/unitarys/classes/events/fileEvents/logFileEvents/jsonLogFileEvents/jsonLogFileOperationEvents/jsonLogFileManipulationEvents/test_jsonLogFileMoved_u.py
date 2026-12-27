"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileMoved
    target = JsonLogFileTarget()
    mothers = (JsonFileMoved, LogFileMoved, JsonLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "jsonLogFileManipulationEvent",
        "event": "json log file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file moved event",
        "classDescription": "class contained all basic information/functinality of a json log file moved event"
    }
