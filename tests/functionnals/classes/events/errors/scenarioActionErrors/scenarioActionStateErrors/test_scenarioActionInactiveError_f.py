"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionInactiveError
    target = ScenarioActionTarget()
