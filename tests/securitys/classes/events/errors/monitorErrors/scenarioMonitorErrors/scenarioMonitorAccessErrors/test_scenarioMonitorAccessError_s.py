"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.scenarioMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorAccessError
    target = ScenarioMonitorTarget()
