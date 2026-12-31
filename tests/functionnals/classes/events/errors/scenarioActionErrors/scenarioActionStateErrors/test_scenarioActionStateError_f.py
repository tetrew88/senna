"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionStateError
    target = ScenarioActionTarget()
