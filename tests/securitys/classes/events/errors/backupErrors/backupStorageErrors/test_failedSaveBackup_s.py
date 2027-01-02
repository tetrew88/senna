"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedSaveBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveBackup
    target = BackupTarget()
