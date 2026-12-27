"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileRotated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileRotated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileRotated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileRotated
    target = LogFileTarget()
    mothers = (LogFileManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "logFileManipulationEvent",
        "event": "log file rotated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file rotated event",
        "classDescription": "class contained all basic information/functinality of a log file rotated event"
    }
