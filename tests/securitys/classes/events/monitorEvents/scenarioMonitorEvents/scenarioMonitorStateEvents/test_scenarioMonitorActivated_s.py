"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorActivated
    target = ScenarioMonitorTarget()
