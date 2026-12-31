"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioActionTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioActionTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioActionTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioActionTimeToLive
    target = ScenarioActionTarget()
