"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorConformityChecked
    target = ScenarioMonitorTarget()
