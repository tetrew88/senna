"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.protocolDeviceComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceComparisonError
    target = ProtocolDeviceTarget()