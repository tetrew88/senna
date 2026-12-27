"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileRenamed
    target = JsonFileTarget()
    mothers = (FileRenamed, JsonFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "jsonFileManipulationEvent",
        "event": "json file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file renamed event",
        "classDescription": "class contained all basic information/functinality of a json file renamed event"
    }
