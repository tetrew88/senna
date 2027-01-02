"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.failedRestoreBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRestoreBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRestoreBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRestoreBackup
    target = BackupTarget()
