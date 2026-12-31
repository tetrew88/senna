"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedResetScenarioActionTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetScenarioActionTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetScenarioActionTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetScenarioActionTimeToLive
    target = ScenarioActionTarget()
