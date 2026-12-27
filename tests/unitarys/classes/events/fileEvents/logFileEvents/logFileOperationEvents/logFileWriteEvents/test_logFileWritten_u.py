"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileWritten
    target = LogFileTarget()
    mothers = (FileWritten, LogFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "logFileWriteEvent",
        "event": "log file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file written event",
        "classDescription": "class contained all basic information/functinality of a log file written event"
    }
