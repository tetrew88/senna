"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionInspected
    target = ScenarioActionTarget()
    mothers = (ScenarioActionAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioActionAccessEvent",
        "event": "scenario action inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action inspected event",
        "classDescription": "class contained all basic information/functinality of a scenario action inspected event"
    }
