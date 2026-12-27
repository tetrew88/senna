"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.failedCheckServerClientEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckServerClientEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckServerClientEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckServerClientEquality
    target = ServerClientTarget()
