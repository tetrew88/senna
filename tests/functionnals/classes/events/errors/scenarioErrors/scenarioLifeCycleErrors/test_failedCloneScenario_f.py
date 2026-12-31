"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedCloneScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneScenario
    target = ScenarioTarget()
