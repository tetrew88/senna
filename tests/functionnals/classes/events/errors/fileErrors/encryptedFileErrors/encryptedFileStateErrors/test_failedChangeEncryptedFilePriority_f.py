"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedChangeEncryptedFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEncryptedFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEncryptedFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEncryptedFilePriority
    target = EncryptedFileTarget()
