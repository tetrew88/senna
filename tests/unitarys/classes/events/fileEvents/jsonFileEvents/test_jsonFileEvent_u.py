"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileEvent
    target = JsonFileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "eventType": "jsonFileEvent",
        "event": "json file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file event",
        "classDescription": "class contained all basic information/functinality of all json file event of the core"
    }
