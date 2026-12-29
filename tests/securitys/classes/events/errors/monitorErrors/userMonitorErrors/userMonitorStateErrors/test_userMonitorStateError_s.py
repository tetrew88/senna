"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStateError
    target = UserMonitorTarget()
