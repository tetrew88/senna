"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorSerialized
    target = EventMonitorTarget()
