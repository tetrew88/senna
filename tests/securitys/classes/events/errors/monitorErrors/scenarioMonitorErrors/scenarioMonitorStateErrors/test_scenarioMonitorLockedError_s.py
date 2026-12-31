"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorLockedError
    target = ScenarioMonitorTarget()
