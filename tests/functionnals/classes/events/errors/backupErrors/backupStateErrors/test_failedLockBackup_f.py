"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedLockBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockBackup
    target = BackupTarget()
