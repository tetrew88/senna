"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.scenarioAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioAccessError
    target = ScenarioTarget()
