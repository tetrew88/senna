"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStarted
    target = ApplicationMonitorTarget()
