"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.failedCheckProtocolDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolDiff
    target = ProtocolTarget()