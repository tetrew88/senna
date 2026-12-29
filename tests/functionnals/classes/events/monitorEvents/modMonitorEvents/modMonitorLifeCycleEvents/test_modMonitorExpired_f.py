"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorExpired
    target = ModMonitorTarget()
