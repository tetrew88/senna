"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.failedCheckServerClientDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckServerClientDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckServerClientDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckServerClientDiff
    target = ServerClientTarget()
