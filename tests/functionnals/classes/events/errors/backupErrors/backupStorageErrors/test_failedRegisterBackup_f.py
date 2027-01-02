"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedRegisterBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterBackup
    target = BackupTarget()
