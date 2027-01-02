"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedUnlockBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockBackup
    target = BackupTarget()
