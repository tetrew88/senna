"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.incompatibleExternalHostComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleExternalHostComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleExternalHostComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleExternalHostComparison
    target = ExternalHostTarget()
