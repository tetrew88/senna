"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorPriorityChanged
    target = ApplicationMonitorTarget()
