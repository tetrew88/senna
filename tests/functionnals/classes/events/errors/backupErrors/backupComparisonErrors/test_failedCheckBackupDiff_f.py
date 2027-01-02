"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.failedCheckBackupDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBackupDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBackupDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBackupDiff
    target = BackupTarget()
