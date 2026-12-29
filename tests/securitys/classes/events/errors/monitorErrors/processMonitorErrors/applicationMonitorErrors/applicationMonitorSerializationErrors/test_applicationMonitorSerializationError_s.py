"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.applicationMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorSerializationError
    target = ApplicationMonitorTarget()
