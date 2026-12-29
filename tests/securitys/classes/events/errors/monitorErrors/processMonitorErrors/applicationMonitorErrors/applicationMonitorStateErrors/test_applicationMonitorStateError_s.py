"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorStateError
    target = ApplicationMonitorTarget()
