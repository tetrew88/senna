"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedChangeScenarioPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioPriority
    target = ScenarioTarget()
