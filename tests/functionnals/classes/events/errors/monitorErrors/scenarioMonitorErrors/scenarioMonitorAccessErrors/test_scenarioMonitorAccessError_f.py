"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.scenarioMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorAccessError
    target = ScenarioMonitorTarget()
