"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorActivated
    target = ScenarioMonitorTarget()
