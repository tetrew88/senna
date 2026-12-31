"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorActiveError
    target = ScenarioMonitorTarget()
