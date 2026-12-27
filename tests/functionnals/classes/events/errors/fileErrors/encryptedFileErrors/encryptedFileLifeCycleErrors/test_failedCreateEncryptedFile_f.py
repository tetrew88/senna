"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedCreateEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateEncryptedFile
    target = EncryptedFileTarget()
