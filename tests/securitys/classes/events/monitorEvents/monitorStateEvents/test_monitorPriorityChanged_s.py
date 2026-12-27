"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorPriorityChanged
    target = MonitorTarget()
