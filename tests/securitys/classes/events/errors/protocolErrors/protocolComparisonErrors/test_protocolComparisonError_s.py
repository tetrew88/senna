"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.protocolComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolComparisonError
    target = ProtocolTarget()