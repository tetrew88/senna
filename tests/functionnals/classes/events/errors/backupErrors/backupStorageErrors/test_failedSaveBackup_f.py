"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedSaveBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveBackup
    target = BackupTarget()
