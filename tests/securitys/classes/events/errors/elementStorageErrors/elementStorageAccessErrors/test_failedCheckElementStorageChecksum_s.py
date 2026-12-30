"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.failedCheckElementStorageChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementStorageChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementStorageChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementStorageChecksum
    target = ElementStorageTarget()