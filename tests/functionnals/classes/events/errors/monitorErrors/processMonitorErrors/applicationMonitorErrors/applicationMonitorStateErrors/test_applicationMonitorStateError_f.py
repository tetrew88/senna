"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStateError
    target = ApplicationMonitorTarget()
