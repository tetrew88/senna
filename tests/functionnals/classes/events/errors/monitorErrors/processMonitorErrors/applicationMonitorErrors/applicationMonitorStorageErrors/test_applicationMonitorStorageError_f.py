"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.applicationMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStorageError
    target = ApplicationMonitorTarget()
