"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorSerializationEvents.scenarioMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorDeserialized
    target = ScenarioMonitorTarget()
