"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorReadOnlyError
    target = ScenarioMonitorTarget()
