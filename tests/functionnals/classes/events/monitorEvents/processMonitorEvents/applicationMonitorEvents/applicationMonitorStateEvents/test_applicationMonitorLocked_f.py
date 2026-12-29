"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorLocked
    target = ApplicationMonitorTarget()
