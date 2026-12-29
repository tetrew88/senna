"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorRegistered
    target = UserMonitorTarget()
