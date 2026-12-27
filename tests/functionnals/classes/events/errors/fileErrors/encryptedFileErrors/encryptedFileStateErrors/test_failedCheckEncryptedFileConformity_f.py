"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedCheckEncryptedFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedFileConformity
    target = EncryptedFileTarget()
