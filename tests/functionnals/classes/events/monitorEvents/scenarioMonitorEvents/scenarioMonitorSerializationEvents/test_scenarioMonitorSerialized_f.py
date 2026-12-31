"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorSerialized
    target = ScenarioMonitorTarget()
