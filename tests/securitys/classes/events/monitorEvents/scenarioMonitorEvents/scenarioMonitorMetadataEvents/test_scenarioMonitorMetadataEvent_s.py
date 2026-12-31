"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorMetadataEvent
    target = ScenarioMonitorTarget()
