"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileOperationEvent
    target = LogFileTarget()
    mothers = (FileOperationEvent, LogFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "logFileOperationEvent",
        "event": "log file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file operation event",
        "classDescription": "class contained all basic information/functinality of all log file operation event of the core"
    }
