"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorUnlocked
    target = UserMonitorTarget()
