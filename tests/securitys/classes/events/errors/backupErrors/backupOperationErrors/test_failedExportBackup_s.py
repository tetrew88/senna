"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedExportBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedExportBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedExportBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedExportBackup
    target = BackupTarget()
