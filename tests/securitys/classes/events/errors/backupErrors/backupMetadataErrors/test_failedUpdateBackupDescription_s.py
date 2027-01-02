"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackupDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackupDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackupDescription
    target = BackupTarget()
