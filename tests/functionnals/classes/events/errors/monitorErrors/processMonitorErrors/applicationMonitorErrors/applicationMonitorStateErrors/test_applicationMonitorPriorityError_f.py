"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorPriorityError
    target = ApplicationMonitorTarget()
