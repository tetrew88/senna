"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTimeToLiveUpdated
    target = ScenarioActionTarget()
