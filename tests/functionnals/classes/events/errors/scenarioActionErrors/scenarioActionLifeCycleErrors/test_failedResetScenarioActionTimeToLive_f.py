"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedResetScenarioActionTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetScenarioActionTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetScenarioActionTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetScenarioActionTimeToLive
    target = ScenarioActionTarget()
