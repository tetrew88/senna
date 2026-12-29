"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorLocked
    target = UserMonitorTarget()
