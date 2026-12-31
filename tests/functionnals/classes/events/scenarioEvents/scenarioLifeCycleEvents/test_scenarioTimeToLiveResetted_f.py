"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTimeToLiveResetted
    target = ScenarioTarget()
