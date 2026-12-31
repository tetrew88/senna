"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionReadOnlyError
    target = ScenarioActionTarget()
