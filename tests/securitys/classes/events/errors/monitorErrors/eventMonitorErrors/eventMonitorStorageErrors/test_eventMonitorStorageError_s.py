"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.eventMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStorageError
    target = EventMonitorTarget()
