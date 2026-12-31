"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.failedSerializeScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeScenarioAction
    target = ScenarioActionTarget()
