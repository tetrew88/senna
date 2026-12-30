"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedResetElementStorageTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetElementStorageTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetElementStorageTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetElementStorageTimeToLive
    target = ElementStorageTarget()