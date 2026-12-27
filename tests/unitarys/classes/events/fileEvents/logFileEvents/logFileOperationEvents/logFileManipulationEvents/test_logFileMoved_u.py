"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileMoved
    target = LogFileTarget()
    mothers = (FileMoved, LogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "logFileManipulationEvent",
        "event": "log file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file moved event",
        "classDescription": "class contained all basic information/functinality of a log file moved event"
    }
