"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorAttributeNotConform
    target = ScenarioMonitorTarget()
