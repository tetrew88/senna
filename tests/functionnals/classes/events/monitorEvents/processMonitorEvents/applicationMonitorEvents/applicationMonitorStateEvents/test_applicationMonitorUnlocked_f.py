"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorUnlocked
    target = ApplicationMonitorTarget()
