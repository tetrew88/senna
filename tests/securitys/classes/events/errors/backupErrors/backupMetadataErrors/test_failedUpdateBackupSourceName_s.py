"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackupSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackupSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackupSourceName
    target = BackupTarget()
