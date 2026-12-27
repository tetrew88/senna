"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileWritten
    target = JsonFileTarget()
    mothers = (FileWritten, JsonFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonFileWriteEvent",
        "event": "json file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file written event",
        "classDescription": "class contained all basic information/functinality of a json file written event"
    }
