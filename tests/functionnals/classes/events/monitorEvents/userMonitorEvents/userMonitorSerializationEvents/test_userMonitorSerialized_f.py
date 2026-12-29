"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorSerialized
    target = UserMonitorTarget()
