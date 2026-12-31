"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionPriorityError
    target = ScenarioActionTarget()
