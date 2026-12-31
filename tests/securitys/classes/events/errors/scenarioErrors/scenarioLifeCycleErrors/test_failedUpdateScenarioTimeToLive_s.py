"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenarioTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTimeToLive
    target = ScenarioTarget()
