"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.failedCheckProtocolEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolEquality
    target = ProtocolTarget()