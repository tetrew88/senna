"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedImportBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedImportBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedImportBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedImportBackup
    target = BackupTarget()
