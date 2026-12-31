"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioUpdated
    target = ScenarioTarget()
