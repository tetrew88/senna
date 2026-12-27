"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileManipulationEvent
    target = JsonFileTarget()
    mothers = (FileManipulationEvent, JsonFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "jsonFileManipulationEvent",
        "event": "json file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file manipulation event",
        "classDescription": "class contained all basic information/functinality of a json file manipulation event"
    }
