"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileManipulationEvent
    target = LogFileTarget()
    mothers = (FileManipulationEvent, LogFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "logFileManipulationEvent",
        "event": "log file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file manipulation event",
        "classDescription": "class contained all basic information/functinality of a log file manipulation event"
    }
