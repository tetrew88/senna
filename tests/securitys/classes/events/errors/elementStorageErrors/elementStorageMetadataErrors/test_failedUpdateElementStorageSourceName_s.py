"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorageSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorageSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorageSourceName
    target = ElementStorageTarget()