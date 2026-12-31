"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionUpdated
    target = ScenarioActionTarget()
