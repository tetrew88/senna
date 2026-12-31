"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionNotConform
    target = ScenarioConditionTarget()
    mothers = (ClassNotConform, ScenarioConditionError)
    defaultValues = {
        "eventType": "scenarioConditionError",
        "event": "scenario condition not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of scenario condition not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario condition not conform error"
    }
