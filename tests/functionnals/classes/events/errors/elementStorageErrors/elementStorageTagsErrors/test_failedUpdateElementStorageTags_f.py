"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedUpdateElementStorageTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorageTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorageTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorageTags
    target = ElementStorageTarget()