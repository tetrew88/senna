"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedUpdateRamTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRamTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRamTags
    target = RamTarget()
