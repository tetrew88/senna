"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorError
    target = UserMonitorTarget()
