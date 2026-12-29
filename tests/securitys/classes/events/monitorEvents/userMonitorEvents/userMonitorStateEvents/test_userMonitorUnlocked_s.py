"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorUnlocked
    target = UserMonitorTarget()
