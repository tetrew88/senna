"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.applicationMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorSerializationError
    target = ApplicationMonitorTarget()
