"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.serverClientComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientComparisonError
    target = ServerClientTarget()
