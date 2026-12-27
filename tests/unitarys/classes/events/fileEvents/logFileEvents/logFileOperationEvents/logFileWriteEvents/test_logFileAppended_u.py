"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileWriteEvents.logFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAppended
    target = LogFileTarget()
    mothers = (FileAppended, LogFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "logFileWriteEvent",
        "event": "log file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file appended event",
        "classDescription": "class contained all basic information/functinality of a log file appended event"
    }
