"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorInitialized
    target = MonitorTarget()
