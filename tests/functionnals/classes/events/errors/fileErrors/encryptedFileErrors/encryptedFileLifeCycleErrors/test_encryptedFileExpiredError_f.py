"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.encryptedFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileExpiredError
    target = EncryptedFileTarget()
