"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileCopied
    target = JsonFileTarget()
    mothers = (FileCopied, JsonFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "jsonFileManipulationEvent",
        "event": "json file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file copied event",
        "classDescription": "class contained all basic information/functinality of a json file copied event"
    }
