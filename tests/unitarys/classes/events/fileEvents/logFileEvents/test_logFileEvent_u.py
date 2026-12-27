"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileEvent
    target = LogFileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "eventType": "logFileEvent",
        "event": "log file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file event",
        "classDescription": "class contained all basic information/functinality of all log file event of the core"
    }
