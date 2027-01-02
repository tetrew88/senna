"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.failedCheckBackupDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBackupDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBackupDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBackupDiff
    target = BackupTarget()
