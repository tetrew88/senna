"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorageIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorageIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorageIdentity
    target = ElementStorageTarget()