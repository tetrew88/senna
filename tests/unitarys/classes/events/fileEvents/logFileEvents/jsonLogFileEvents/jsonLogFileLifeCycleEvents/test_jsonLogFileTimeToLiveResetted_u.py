"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTimeToLiveResetted
    target = JsonLogFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (JsonFileTimeToLiveResetted, LogFileTimeToLiveResetted, JsonLogFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a json log file time to live resetted event"
    }
