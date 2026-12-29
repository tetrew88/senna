"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorPriorityError
    target = UserMonitorTarget()
