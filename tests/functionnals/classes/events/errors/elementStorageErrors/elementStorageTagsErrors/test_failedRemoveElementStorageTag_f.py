"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedRemoveElementStorageTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveElementStorageTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveElementStorageTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveElementStorageTag
    target = ElementStorageTarget()