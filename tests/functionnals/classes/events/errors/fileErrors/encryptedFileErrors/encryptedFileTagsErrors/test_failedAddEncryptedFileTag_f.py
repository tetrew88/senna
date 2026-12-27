"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedAddEncryptedFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddEncryptedFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddEncryptedFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddEncryptedFileTag
    target = EncryptedFileTarget()
