"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileDeleted
    target = JsonFileTarget()
    mothers = (FileDeleted, JsonFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "jsonFileManipulationEvent",
        "event": "json file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file deleted event",
        "classDescription": "class contained all basic information/functinality of a json file deleted event"
    }
