"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTimeToLiveUpdated
    target = ScenarioTarget()
