"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.incompatibleExternalHostComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleExternalHostComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleExternalHostComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleExternalHostComparison
    target = ExternalHostTarget()
