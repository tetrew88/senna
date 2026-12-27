"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedCheckProcessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessChecksum
    target = ProcessTarget()
