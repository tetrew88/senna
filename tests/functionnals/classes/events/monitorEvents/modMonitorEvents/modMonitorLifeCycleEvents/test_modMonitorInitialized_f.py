"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorInitialized
    target = ModMonitorTarget()
