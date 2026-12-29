"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorDisabled
    target = ApplicationMonitorTarget()
