"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorStateChanged
    target = ScenarioMonitorTarget()
