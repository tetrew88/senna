"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorEvent
    target = UserMonitorTarget()
