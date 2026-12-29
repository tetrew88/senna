"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorUnlockedError
    target = ApplicationMonitorTarget()
