"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorSerializationEvent
    target = MonitorTarget()
