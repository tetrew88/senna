"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTimeToLiveUpdated
    target = JsonFileTarget()
    mothers = (FileTimeToLiveUpdated, JsonFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a json file time to live updated event"
    }
