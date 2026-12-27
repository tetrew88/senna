"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileInitialized
    target = JsonFileTarget()
    mothers = (FileInitialized, JsonFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file initialized event",
        "classDescription": "class contained all basic information/functinality of a json file initialized event"
    }
