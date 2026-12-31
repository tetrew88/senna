"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioError
    target = ScenarioTarget()
    mothers = (ScenarioEvent, ClassError)
    defaultValues = {
        "eventType": "scenarioError",
        "event": "scenario error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario error",
        "classDescription": "class contained all basic information/functinality of all scenario error of the core"
    }
