"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedAddElementStorageTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddElementStorageTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddElementStorageTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddElementStorageTag
    target = ElementStorageTarget()