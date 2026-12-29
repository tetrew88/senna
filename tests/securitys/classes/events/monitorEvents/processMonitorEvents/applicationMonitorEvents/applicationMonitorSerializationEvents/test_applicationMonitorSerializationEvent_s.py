"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorSerializationEvent
    target = ApplicationMonitorTarget()
