"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorDeserialized
    target = UserMonitorTarget()
