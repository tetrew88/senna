"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedUnregisterBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterBackup
    target = BackupTarget()
