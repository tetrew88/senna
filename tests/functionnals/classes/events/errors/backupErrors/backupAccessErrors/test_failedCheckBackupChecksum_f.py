"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.failedCheckBackupChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBackupChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBackupChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBackupChecksum
    target = BackupTarget()
