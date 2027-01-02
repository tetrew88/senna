"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedResetBackupTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetBackupTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetBackupTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetBackupTimeToLive
    target = BackupTarget()
