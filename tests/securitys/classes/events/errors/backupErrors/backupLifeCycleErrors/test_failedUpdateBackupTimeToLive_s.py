"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackupTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackupTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackupTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackupTimeToLive
    target = BackupTarget()
