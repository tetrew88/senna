"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerSourceNameUpdated
    target = ScenarioTriggerTarget()
