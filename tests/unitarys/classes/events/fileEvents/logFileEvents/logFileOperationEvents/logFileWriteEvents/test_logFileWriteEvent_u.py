"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileWriteEvent
    target = LogFileTarget()
    mothers = (FileWriteEvent, LogFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "logFileWriteEvent",
        "event": "log file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file write event",
        "classDescription": "class contained all basic information/functinality of a log file write event"
    }
