"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActiveError
    target = ScenarioTarget()
