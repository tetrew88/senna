"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.scenarioExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioExpiredError
    target = ScenarioTarget()
