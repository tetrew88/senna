"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.incompatibleHostComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleHostComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleHostComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleHostComparison
    target = HostTarget()
