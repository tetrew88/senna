"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorSerializationEvent
    target = ModMonitorTarget()
