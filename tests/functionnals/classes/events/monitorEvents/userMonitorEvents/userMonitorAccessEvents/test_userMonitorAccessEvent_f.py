"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorAccessEvent
    target = UserMonitorTarget()
