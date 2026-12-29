"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorSerialized
    target = UserMonitorTarget()
