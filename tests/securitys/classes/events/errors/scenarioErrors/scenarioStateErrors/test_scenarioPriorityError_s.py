"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioPriorityError
    target = ScenarioTarget()
