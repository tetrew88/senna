"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActivated
    target = ScenarioTarget()
