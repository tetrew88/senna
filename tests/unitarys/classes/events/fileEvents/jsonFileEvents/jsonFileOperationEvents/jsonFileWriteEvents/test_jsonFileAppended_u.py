"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileAppended
    target = JsonFileTarget()
    mothers = (FileAppended, JsonFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "jsonFileWriteEvent",
        "event": "json file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file appended event",
        "classDescription": "class contained all basic information/functinality of a json file appended event"
    }
