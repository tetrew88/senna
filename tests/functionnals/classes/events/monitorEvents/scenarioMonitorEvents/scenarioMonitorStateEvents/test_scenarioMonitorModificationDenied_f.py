"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorModificationDenied
    target = ScenarioMonitorTarget()
