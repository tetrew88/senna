"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.processMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorSerializationError
    target = ProcessMonitorTarget()
