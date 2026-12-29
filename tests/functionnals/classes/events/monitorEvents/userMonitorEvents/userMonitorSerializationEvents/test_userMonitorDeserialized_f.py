"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorDeserialized
    target = UserMonitorTarget()
