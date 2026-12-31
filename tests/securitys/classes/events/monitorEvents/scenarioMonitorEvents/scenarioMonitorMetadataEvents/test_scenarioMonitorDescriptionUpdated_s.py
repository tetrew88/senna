"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorDescriptionUpdated
    target = ScenarioMonitorTarget()
