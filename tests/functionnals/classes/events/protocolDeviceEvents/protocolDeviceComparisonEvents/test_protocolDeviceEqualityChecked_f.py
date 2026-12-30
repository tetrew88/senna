"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceEqualityChecked
    target = ProtocolDeviceTarget()