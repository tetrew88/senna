"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedLoadBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadBackup
    target = BackupTarget()
