"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedDisableBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableBackup
    target = BackupTarget()
