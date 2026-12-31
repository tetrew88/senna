"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.scenarioAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioAccessDenied
    target = ScenarioTarget()
