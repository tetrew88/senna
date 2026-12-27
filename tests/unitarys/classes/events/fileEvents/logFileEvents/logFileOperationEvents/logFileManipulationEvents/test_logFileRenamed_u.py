"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileRenamed
    target = LogFileTarget()
    mothers = (FileRenamed, LogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "logFileManipulationEvent",
        "event": "log file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file renamed event",
        "classDescription": "class contained all basic information/functinality of a log file renamed event"
    }
