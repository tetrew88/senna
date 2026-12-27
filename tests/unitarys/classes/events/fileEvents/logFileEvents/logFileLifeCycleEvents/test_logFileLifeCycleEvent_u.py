"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileLifeCycleEvent
    target = LogFileTarget()
    mothers = (FileLifeCycleEvent, LogFileEvent)
    defaultValues = {
        "eventType": "logFileLifeCycleEvent",
        "event": "log file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file life cycle event",
        "classDescription": "class contained all basic information/functinality of a log file life cycle event"
    }
