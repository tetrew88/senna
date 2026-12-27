"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorSerialized
    target = MonitorTarget()
