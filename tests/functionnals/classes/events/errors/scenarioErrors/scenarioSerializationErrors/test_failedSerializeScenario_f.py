"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.failedSerializeScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeScenario
    target = ScenarioTarget()
