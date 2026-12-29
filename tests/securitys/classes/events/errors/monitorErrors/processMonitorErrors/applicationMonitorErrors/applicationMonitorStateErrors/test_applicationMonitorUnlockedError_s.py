"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorUnlockedError
    target = ApplicationMonitorTarget()
