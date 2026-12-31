"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedResetScenarioTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetScenarioTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetScenarioTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetScenarioTimeToLive
    target = ScenarioTarget()
