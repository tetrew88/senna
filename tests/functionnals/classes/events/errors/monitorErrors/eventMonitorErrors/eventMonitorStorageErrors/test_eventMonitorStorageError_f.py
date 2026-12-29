"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.eventMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStorageError
    target = EventMonitorTarget()
