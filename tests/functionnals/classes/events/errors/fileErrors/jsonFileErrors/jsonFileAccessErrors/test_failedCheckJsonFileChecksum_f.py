"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedCheckJsonFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonFileChecksum
    target = JsonFileTarget()
