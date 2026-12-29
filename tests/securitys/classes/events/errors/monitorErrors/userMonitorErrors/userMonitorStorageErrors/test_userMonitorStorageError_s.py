"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.userMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStorageError
    target = UserMonitorTarget()
