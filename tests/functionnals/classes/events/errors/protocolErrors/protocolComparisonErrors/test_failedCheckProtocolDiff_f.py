"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.failedCheckProtocolDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolDiff
    target = ProtocolTarget()