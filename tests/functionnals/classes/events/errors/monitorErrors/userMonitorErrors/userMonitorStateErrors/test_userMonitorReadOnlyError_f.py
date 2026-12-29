"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorReadOnlyError
    target = UserMonitorTarget()
