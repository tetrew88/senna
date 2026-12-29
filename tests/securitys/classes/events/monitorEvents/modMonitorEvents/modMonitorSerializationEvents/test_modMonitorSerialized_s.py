"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorSerialized
    target = ModMonitorTarget()
