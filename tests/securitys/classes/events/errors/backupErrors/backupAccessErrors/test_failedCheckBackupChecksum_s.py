"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.failedCheckBackupChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBackupChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBackupChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBackupChecksum
    target = BackupTarget()
