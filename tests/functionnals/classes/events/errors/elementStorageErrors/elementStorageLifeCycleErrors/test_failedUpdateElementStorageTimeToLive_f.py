"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedUpdateElementStorageTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorageTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorageTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorageTimeToLive
    target = ElementStorageTarget()