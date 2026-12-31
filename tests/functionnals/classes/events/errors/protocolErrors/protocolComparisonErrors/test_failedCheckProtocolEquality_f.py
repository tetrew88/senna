"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.failedCheckProtocolEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolEquality
    target = ProtocolTarget()