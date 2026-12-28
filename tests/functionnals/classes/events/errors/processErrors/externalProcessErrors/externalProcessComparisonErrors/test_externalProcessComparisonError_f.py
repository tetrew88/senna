"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.externalProcessComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessComparisonError
    target = ExternalProcessTarget()
