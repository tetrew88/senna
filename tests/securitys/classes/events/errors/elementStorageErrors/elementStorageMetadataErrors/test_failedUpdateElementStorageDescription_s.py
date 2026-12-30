"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorageDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorageDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorageDescription
    target = ElementStorageTarget()