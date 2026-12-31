"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.scenarioMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorAccessDenied
    target = ScenarioMonitorTarget()
