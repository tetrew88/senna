"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileLifeCycleEvent
    target = JsonFileTarget()
    mothers = (FileLifeCycleEvent, JsonFileEvent)
    defaultValues = {
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file life cycle event",
        "classDescription": "class contained all basic information/functinality of a json file life cycle event"
    }
