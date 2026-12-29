"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.eventMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorSerializationError
    target = EventMonitorTarget()
