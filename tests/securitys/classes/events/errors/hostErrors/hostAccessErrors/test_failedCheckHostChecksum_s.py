"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.failedCheckHostChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostChecksum
    target = HostTarget()
