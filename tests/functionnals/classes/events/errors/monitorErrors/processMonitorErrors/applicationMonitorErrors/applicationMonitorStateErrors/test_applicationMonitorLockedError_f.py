"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorLockedError
    target = ApplicationMonitorTarget()
