"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTimeToLiveResetted
    target = JsonFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveResetted, JsonFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a json file time to live resetted event"
    }
