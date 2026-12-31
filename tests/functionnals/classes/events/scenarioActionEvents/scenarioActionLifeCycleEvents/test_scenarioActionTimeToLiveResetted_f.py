"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTimeToLiveResetted
    target = ScenarioActionTarget()
