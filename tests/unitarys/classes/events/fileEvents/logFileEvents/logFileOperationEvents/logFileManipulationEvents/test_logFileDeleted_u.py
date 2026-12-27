"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileDeleted
    target = LogFileTarget()
    mothers = (FileDeleted, LogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "logFileManipulationEvent",
        "event": "log file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file deleted event",
        "classDescription": "class contained all basic information/functinality of a log file deleted event"
    }
