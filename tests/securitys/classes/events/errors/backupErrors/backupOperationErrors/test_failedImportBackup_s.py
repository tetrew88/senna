"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedImportBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedImportBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedImportBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedImportBackup
    target = BackupTarget()
