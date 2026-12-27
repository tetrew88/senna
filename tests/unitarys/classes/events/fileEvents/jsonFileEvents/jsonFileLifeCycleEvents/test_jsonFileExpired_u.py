"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileExpired
    target = JsonFileTarget()
    mothers = (FileExpired, JsonFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file expired event",
        "classDescription": "class contained all basic information/functinality of a json file expired event"
    }
