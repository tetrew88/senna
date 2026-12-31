"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTimeToLiveUpdated
    target = ScenarioActionTarget()
