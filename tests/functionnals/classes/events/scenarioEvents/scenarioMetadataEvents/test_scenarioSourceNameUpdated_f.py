"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioSourceNameUpdated
    target = ScenarioTarget()
