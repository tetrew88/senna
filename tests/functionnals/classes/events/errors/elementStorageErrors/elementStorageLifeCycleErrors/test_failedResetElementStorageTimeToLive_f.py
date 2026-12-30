"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedResetElementStorageTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetElementStorageTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetElementStorageTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetElementStorageTimeToLive
    target = ElementStorageTarget()