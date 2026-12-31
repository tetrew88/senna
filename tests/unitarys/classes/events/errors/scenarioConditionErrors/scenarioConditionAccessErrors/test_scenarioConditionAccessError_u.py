"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.scenarioConditionAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionAccessError
    target = ScenarioConditionTarget()
    mothers = (ClassAccessError, ScenarioConditionError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioConditionAccessError",
        "event": "scenario condition access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario condition access error",
        "classDescription": "class contained all basic information/functinality of all scenario condition access error of the core"
    }
