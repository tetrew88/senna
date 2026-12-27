"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.encryptedFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileExpiredError
    target = EncryptedFileTarget()
