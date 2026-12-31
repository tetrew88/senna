"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioReadOnlyError
    target = ScenarioTarget()
