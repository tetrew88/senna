"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.incompatibleExternalProcessComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleExternalProcessComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleExternalProcessComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleExternalProcessComparison
    target = ExternalProcessTarget()
