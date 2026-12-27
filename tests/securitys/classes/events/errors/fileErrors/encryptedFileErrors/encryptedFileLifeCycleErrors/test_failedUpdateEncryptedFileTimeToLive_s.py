"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedUpdateEncryptedFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFileTimeToLive
    target = EncryptedFileTarget()
