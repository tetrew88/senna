"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.incompatibleExternalProcessComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleExternalProcessComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleExternalProcessComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleExternalProcessComparison
    target = ExternalProcessTarget()
