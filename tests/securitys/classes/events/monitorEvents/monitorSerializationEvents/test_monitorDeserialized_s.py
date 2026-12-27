"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorDeserialized
    target = MonitorTarget()
