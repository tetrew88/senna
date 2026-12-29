"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorLockedError
    target = ApplicationMonitorTarget()
