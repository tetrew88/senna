"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioLockedError
    target = ScenarioTarget()
