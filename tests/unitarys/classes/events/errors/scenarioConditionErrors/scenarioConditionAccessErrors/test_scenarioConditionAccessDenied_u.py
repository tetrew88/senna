"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.scenarioConditionAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionAccessDenied
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioConditionAccessError",
        "event": "scenario condition access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of scenario condition access denied error",
        "classDescription": "class contained all basic information/functinality of a scenario condition access denied error"
    }
