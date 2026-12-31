"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionUnlockedError
    target = ScenarioActionTarget()
