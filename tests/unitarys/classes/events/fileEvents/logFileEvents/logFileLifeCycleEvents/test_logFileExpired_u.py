"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileExpired
    target = LogFileTarget()
    mothers = (FileExpired, LogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "logFileLifeCycleEvent",
        "event": "log file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file expired event",
        "classDescription": "class contained all basic information/functinality of a log file expired event"
    }
