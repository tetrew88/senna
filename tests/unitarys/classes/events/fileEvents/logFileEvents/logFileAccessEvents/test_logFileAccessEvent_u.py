"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAccessEvent
    target = LogFileTarget()
    mothers = (FileAccessEvent, LogFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "logFileAccessEvent",
        "event": "log file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file access event",
        "classDescription": "class contained all basic information/functinality of a log file access event"
    }
