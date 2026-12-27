"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileWriteEvent
    target = JsonFileTarget()
    mothers = (FileWriteEvent, JsonFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonFileWriteEvent",
        "event": "json file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file write event",
        "classDescription": "class contained all basic information/functinality of a json file write event"
    }
