"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStorageEvent
    target = UserMonitorTarget()
