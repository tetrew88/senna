"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTimeToLiveResetted
    target = ScenarioTarget()
