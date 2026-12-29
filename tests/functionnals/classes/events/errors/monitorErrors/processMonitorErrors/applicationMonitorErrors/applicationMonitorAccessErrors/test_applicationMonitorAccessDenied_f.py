"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.applicationMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorAccessDenied
    target = ApplicationMonitorTarget()
