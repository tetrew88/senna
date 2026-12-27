"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.processMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorSerializationError
    target = ProcessMonitorTarget()
