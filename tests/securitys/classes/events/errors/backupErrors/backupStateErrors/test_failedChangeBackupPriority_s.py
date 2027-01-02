"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedChangeBackupPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBackupPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBackupPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBackupPriority
    target = BackupTarget()
