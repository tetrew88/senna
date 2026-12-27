"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileCreated
    target = JsonFileTarget()
    mothers = (FileCreated, JsonFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file created event",
        "classDescription": "class contained all basic information/functinality of a json file created event"
    }
