"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.failedCheckApplicationChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationChecksum
    target = ApplicationTarget()
