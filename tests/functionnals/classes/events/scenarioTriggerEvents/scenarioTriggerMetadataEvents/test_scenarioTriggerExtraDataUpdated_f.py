"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerExtraDataUpdated
    target = ScenarioTriggerTarget()
