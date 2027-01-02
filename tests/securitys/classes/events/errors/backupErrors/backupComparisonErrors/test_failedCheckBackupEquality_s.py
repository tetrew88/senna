"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.failedCheckBackupEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBackupEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBackupEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBackupEquality
    target = BackupTarget()
