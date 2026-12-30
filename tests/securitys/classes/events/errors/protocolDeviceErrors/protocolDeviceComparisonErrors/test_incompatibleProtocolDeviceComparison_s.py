"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.incompatibleProtocolDeviceComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProtocolDeviceComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProtocolDeviceComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProtocolDeviceComparison
    target = ProtocolDeviceTarget()