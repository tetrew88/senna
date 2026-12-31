"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorReadOnlyError
    target = ScenarioMonitorTarget()
