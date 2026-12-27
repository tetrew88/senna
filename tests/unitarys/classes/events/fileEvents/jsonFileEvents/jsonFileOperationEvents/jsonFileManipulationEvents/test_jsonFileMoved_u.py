"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileMoved
    target = JsonFileTarget()
    mothers = (FileMoved, JsonFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "jsonFileManipulationEvent",
        "event": "json file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file moved event",
        "classDescription": "class contained all basic information/functinality of a json file moved event"
    }
