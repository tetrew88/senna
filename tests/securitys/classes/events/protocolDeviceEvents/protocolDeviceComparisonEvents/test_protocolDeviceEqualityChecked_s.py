"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceEqualityChecked
    target = ProtocolDeviceTarget()