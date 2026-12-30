"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.failedCheckElementStorageChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementStorageChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementStorageChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementStorageChecksum
    target = ElementStorageTarget()