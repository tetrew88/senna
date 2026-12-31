"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.protocolComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolComparisonError
    target = ProtocolTarget()