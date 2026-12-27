"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedRemoveEncryptedFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveEncryptedFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveEncryptedFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveEncryptedFileTag
    target = EncryptedFileTarget()
