"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.failedCheckBackupEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBackupEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBackupEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBackupEquality
    target = BackupTarget()
