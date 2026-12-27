"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedChangeEncryptedFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEncryptedFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEncryptedFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEncryptedFileState
    target = EncryptedFileTarget()
