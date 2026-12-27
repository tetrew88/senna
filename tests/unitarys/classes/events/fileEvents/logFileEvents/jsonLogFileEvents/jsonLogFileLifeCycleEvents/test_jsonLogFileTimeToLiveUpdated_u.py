"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTimeToLiveUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileTimeToLiveUpdated, LogFileTimeToLiveUpdated, JsonLogFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a json log file time to live updated event"
    }
