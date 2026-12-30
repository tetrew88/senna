"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorageDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorageDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorageDescription
    target = ElementStorageTarget()