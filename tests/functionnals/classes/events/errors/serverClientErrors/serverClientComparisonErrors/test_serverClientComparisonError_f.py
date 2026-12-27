"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.serverClientComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientComparisonError
    target = ServerClientTarget()
