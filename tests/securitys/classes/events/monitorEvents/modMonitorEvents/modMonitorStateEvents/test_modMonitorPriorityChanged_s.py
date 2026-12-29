"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorPriorityChanged
    target = ModMonitorTarget()
