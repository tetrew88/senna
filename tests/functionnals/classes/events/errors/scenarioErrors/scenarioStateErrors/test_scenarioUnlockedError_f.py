"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioUnlockedError
    target = ScenarioTarget()
