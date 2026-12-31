"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.scenarioMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorAccessDenied
    target = ScenarioMonitorTarget()
