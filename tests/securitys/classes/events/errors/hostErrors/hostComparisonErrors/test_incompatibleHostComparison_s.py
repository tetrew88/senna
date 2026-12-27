"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.incompatibleHostComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleHostComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleHostComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleHostComparison
    target = HostTarget()
