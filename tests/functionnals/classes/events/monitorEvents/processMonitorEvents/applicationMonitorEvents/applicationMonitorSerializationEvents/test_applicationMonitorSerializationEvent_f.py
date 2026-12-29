"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorSerializationEvent
    target = ApplicationMonitorTarget()
