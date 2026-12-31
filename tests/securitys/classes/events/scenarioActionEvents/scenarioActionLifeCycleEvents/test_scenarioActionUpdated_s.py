"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionUpdated
    target = ScenarioActionTarget()
