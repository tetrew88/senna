"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioNotConform
    target = ScenarioTarget()
    mothers = (ClassNotConform, ScenarioError)
    defaultValues = {
        "eventType": "scenarioError",
        "event": "scenario not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of scenario not conform error",
        "classDescription": "class contained all basic information/functinality of a scenario not conform error"
    }
