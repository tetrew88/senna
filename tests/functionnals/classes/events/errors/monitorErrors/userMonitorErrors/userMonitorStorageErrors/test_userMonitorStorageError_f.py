"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.userMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStorageError
    target = UserMonitorTarget()
