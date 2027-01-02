"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedChangeBackupState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBackupState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBackupState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBackupState
    target = BackupTarget()
