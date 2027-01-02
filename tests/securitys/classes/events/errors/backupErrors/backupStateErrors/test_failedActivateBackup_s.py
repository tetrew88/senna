"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedActivateBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateBackup
    target = BackupTarget()
