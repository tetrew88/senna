"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorExpired
    target = MonitorTarget()
