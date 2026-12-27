"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileUpdated
    target = JsonFileTarget()
    mothers = (FileUpdated, JsonFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file updated event",
        "classDescription": "class contained all basic information/functinality of a json file updated event"
    }
