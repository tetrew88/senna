"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorPriorityChanged
    target = ModMonitorTarget()
