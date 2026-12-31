"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.incompatibleProtocolComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProtocolComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProtocolComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProtocolComparison
    target = ProtocolTarget()