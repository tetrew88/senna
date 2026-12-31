"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAccessErrors.scenarioActionAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionAccessDenied
    target = ScenarioActionTarget()
