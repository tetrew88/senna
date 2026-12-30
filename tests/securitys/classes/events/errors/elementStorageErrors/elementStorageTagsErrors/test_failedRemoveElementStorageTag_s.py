"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedRemoveElementStorageTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveElementStorageTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveElementStorageTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveElementStorageTag
    target = ElementStorageTarget()