"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedExportBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedExportBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedExportBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedExportBackup
    target = BackupTarget()
