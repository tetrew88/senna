"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorCloned
    target = MonitorTarget()
