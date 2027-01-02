"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedRegisterBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterBackup
    target = BackupTarget()
