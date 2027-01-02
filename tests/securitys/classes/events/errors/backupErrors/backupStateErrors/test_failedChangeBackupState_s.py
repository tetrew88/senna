"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedChangeBackupState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBackupState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBackupState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBackupState
    target = BackupTarget()
