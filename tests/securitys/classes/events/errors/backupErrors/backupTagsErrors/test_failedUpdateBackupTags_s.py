"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedUpdateBackupTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackupTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackupTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackupTags
    target = BackupTarget()
