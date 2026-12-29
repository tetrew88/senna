"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.applicationMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorStorageError
    target = ApplicationMonitorTarget()
