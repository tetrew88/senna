"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.failedCheckUserChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserChecksum
    target = UserTarget()
