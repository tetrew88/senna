"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedUnregisterBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterBackup
    target = BackupTarget()
