"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorActiveError
    target = ApplicationMonitorTarget()
