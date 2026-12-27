"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTimeToLiveResetted
    target = LogFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveResetted, LogFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "logFileLifeCycleEvent",
        "event": "log file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a log file time to live resetted event"
    }
