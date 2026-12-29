"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorActiveError
    target = ApplicationMonitorTarget()
