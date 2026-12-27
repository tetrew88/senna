"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedCheckFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckFileChecksum
    target = FileTarget()
