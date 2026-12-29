"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStateChanged
    target = ApplicationMonitorTarget()
