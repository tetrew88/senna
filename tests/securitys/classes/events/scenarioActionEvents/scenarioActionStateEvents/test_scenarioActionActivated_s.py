"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionActivated
    target = ScenarioActionTarget()
