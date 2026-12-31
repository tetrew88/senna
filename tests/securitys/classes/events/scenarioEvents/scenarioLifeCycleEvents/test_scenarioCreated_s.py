"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioCreated
    target = ScenarioTarget()
