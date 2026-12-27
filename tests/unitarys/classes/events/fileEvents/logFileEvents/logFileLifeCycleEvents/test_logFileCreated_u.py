"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileCreated
    target = LogFileTarget()
    mothers = (FileCreated, LogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "logFileLifeCycleEvent",
        "event": "log file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file created event",
        "classDescription": "class contained all basic information/functinality of a log file created event"
    }
