"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorageExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorageExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorageExtraData
    target = ElementStorageTarget()