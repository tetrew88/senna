"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTimeToLiveUpdated
    target = LogFileTarget()
    mothers = (FileTimeToLiveUpdated, LogFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "logFileLifeCycleEvent",
        "event": "log file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a log file time to live updated event"
    }
