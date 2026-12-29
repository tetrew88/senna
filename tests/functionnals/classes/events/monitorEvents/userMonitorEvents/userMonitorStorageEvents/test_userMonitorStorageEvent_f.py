"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStorageEvent
    target = UserMonitorTarget()
