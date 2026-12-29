"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorSerializationEvent
    target = UserMonitorTarget()
