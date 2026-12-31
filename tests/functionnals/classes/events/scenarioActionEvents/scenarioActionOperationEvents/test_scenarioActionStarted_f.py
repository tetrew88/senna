"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionStarted
    target = ScenarioActionTarget()
