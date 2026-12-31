"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedChangeScenarioPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioPriority
    target = ScenarioTarget()
