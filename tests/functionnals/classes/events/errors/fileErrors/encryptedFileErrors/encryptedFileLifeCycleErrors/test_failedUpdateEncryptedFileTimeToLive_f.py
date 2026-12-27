"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedUpdateEncryptedFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFileTimeToLive
    target = EncryptedFileTarget()
