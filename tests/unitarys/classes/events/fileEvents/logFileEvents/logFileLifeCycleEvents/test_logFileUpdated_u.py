"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileUpdated
    target = LogFileTarget()
    mothers = (FileUpdated, LogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "logFileLifeCycleEvent",
        "event": "log file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file updated event",
        "classDescription": "class contained all basic information/functinality of a log file updated event"
    }
