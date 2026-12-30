"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedUpdateElementStorageTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorageTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorageTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorageTimeToLive
    target = ElementStorageTarget()