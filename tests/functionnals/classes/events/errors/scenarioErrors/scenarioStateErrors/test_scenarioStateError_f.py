"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStateError
    target = ScenarioTarget()
