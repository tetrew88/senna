"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionCreated
    target = ScenarioActionTarget()
