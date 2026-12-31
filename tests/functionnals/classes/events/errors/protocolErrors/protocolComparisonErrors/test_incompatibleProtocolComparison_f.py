"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.incompatibleProtocolComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProtocolComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProtocolComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProtocolComparison
    target = ProtocolTarget()