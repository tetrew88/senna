"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileInitialized
    target = LogFileTarget()
    mothers = (FileInitialized, LogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "logFileLifeCycleEvent",
        "event": "log file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file initialized event",
        "classDescription": "class contained all basic information/functinality of a log file initialized event"
    }
