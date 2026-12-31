"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTimeToLiveUpdated
    target = ScenarioTarget()
