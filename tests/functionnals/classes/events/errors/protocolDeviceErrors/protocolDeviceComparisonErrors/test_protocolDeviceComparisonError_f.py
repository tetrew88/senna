"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.protocolDeviceComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceComparisonError
    target = ProtocolDeviceTarget()