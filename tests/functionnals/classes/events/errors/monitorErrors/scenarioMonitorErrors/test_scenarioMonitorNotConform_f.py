"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorNotConform
    target = ScenarioMonitorTarget()
