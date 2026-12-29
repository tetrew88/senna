"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorLocked
    target = UserMonitorTarget()
