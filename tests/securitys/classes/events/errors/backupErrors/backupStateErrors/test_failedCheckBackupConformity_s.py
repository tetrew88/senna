"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedCheckBackupConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBackupConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBackupConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBackupConformity
    target = BackupTarget()
