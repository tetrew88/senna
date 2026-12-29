"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorDeserialized
    target = ModMonitorTarget()
