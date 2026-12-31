"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenarioTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTimeToLive
    target = ScenarioTarget()
