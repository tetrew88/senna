"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorInspected
    target = ScenarioMonitorTarget()
