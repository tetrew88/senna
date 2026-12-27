"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFilePriorityChanged
    target = JsonFileTarget()
    mothers = (FilePriorityChanged, JsonFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "jsonFileStateEvent",
        "event": "json file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file priority changed event",
        "classDescription": "class contained all basic information/functinality of a json file priority changed event"
    }
