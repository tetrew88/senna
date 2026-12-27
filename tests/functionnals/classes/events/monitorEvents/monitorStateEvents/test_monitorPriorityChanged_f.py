"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorPriorityChanged
    target = MonitorTarget()
