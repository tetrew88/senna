"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorageIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorageIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorageIdentity
    target = ElementStorageTarget()