"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorSerialized
    target = ModMonitorTarget()
