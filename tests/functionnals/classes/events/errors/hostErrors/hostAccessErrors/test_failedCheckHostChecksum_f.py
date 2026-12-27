"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.failedCheckHostChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostChecksum
    target = HostTarget()
