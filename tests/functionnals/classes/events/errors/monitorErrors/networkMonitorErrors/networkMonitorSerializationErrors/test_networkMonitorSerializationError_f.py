"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.networkMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorSerializationError
    target = NetworkMonitorTarget()
