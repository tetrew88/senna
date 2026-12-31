"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionAccessEvent
    target = ScenarioActionTarget()
    mothers = (ClassAccessEvent, ScenarioActionEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioActionAccessEvent",
        "event": "scenario action access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action access event",
        "classDescription": "class contained all basic information/functinality of a scenario action access event"
    }
