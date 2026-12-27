"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.failedCheckServerClientDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckServerClientDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckServerClientDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckServerClientDiff
    target = ServerClientTarget()
