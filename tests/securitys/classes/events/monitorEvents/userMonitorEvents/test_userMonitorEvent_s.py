"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorEvent
    target = UserMonitorTarget()
