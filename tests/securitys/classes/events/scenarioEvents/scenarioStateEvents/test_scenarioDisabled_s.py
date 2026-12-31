"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioDisabled
    target = ScenarioTarget()
