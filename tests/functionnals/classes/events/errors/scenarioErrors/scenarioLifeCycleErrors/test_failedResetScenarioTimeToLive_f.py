"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedResetScenarioTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetScenarioTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetScenarioTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetScenarioTimeToLive
    target = ScenarioTarget()
