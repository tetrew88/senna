"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTimeToLiveResetted
    target = ScenarioActionTarget()
