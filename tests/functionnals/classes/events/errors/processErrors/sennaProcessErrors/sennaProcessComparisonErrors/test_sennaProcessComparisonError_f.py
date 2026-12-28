"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessComparisonErrors.sennaProcessComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessComparisonError
    target = SennaProcessTarget()
