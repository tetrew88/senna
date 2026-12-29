"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorReadOnlyError
    target = ApplicationMonitorTarget()
