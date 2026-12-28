"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.externalProcessComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessComparisonError
    target = ExternalProcessTarget()
