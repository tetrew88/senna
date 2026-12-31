"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorChecksumVerified
    target = ScenarioMonitorTarget()
