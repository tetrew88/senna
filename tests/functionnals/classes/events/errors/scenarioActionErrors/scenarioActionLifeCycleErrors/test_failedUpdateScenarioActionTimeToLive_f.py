"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioActionTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioActionTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioActionTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioActionTimeToLive
    target = ScenarioActionTarget()
