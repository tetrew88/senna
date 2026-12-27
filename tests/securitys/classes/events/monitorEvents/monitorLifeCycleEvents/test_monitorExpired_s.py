"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorExpired
    target = MonitorTarget()
