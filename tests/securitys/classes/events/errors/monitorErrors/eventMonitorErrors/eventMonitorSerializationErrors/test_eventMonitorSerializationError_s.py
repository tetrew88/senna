"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.eventMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorSerializationError
    target = EventMonitorTarget()
