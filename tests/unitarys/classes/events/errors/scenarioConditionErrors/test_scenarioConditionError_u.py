"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionError
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionEvent, ClassError)
    defaultValues = {
        "eventType": "scenarioConditionError",
        "event": "scenario condition error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition error",
        "classDescription": "class contained all basic information/functinality of all scenario condition error of the core"
    }
