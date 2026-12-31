"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioAccessEvent
    target = ScenarioTarget()
    mothers = (ClassAccessEvent, ScenarioEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioAccessEvent",
        "event": "scenario access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario access event",
        "classDescription": "class contained all basic information/functinality of a scenario access event"
    }
