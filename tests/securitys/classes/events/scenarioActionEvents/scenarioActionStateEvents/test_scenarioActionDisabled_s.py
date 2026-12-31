"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionDisabled
    target = ScenarioActionTarget()
