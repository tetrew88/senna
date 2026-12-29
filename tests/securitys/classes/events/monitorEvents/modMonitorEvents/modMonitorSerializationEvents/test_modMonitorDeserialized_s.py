"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorDeserialized
    target = ModMonitorTarget()
