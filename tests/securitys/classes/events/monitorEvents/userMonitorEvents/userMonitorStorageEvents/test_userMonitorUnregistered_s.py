"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorUnregistered
    target = UserMonitorTarget()
