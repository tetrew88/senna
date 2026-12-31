"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionLockedError
    target = ScenarioActionTarget()
