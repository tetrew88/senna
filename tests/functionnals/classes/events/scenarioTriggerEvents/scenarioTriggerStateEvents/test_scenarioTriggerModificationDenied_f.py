"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerModificationDenied
    target = ScenarioTriggerTarget()
