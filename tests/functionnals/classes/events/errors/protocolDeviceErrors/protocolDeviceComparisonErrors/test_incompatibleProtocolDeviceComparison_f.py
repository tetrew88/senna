"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.incompatibleProtocolDeviceComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProtocolDeviceComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProtocolDeviceComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProtocolDeviceComparison
    target = ProtocolDeviceTarget()