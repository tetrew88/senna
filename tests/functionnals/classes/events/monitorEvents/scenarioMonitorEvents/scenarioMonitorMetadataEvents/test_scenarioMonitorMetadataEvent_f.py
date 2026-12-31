"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorMetadataEvent
    target = ScenarioMonitorTarget()
