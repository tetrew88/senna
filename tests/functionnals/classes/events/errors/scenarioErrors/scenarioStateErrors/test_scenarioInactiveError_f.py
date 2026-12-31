"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioInactiveError
    target = ScenarioTarget()
