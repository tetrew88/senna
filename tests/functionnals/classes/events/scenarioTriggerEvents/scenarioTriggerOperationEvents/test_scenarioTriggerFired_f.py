"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerOperationEvents.scenarioTriggerFired import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerFired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerFired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerFired
    target = ScenarioTriggerTarget()
