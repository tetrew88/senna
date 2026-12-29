"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorSerializationEvent
    target = UserMonitorTarget()
