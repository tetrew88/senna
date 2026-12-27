"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorSerializationErrors.networkMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorSerializationError
    target = NetworkMonitorTarget()
