"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedRestoreBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRestoreBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRestoreBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRestoreBackup
    target = BackupTarget()
