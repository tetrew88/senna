"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedUpdateElementStorageTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorageTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorageTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorageTags
    target = ElementStorageTarget()