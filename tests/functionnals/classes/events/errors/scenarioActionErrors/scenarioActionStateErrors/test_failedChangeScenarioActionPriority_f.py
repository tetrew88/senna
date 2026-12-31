"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedChangeScenarioActionPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioActionPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioActionPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioActionPriority
    target = ScenarioActionTarget()
