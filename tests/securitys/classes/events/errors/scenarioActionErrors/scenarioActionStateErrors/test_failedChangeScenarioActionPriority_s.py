"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedChangeScenarioActionPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioActionPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioActionPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioActionPriority
    target = ScenarioActionTarget()
