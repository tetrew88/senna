"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackupExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackupExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackupExtraData
    target = BackupTarget()
