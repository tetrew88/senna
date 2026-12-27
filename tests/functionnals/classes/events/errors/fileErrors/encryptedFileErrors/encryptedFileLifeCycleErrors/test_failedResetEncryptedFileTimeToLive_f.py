"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedResetEncryptedFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetEncryptedFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetEncryptedFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetEncryptedFileTimeToLive
    target = EncryptedFileTarget()
