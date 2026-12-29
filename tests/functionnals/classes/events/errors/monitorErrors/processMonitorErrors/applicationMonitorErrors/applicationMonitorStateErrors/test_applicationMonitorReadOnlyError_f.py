"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorReadOnlyError
    target = ApplicationMonitorTarget()
