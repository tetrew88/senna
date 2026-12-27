"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedResetEncryptedFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetEncryptedFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetEncryptedFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetEncryptedFileTimeToLive
    target = EncryptedFileTarget()
