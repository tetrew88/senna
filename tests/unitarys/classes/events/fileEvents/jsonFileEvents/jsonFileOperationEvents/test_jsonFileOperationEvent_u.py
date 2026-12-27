"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileOperationEvent
    target = JsonFileTarget()
    mothers = (FileOperationEvent, JsonFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonFileOperationEvent",
        "event": "json file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file operation event",
        "classDescription": "class contained all basic information/functinality of all json file operation event of the core"
    }
