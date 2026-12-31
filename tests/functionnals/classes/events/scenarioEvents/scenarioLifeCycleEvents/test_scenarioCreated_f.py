"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioCreated
    target = ScenarioTarget()
