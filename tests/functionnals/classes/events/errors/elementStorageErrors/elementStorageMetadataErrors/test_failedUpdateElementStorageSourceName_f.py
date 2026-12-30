"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorageSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorageSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorageSourceName
    target = ElementStorageTarget()