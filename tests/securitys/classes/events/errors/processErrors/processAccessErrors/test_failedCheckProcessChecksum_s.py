"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedCheckProcessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessChecksum
    target = ProcessTarget()
