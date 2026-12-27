"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileAccessEvent
    target = JsonFileTarget()
    mothers = (FileAccessEvent, JsonFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonFileAccessEvent",
        "event": "json file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file access event",
        "classDescription": "class contained all basic information/functinality of a json file access event"
    }
