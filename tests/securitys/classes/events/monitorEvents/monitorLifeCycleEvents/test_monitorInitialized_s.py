"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorInitialized
    target = MonitorTarget()
