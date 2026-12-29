"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorDeserialized
    target = EventMonitorTarget()
