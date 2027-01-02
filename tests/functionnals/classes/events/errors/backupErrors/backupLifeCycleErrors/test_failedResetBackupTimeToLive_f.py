"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedResetBackupTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetBackupTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetBackupTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetBackupTimeToLive
    target = BackupTarget()
