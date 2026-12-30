"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorageExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorageExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorageExtraData
    target = ElementStorageTarget()