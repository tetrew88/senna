"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedUnlockBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockBackup
    target = BackupTarget()
