"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.applicationMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorAccessDenied
    target = ApplicationMonitorTarget()
