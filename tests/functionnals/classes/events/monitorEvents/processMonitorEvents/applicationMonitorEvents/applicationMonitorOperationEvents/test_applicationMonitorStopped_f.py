"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStopped
    target = ApplicationMonitorTarget()
