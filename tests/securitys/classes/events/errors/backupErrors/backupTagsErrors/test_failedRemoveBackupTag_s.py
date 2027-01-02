"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedRemoveBackupTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveBackupTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveBackupTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveBackupTag
    target = BackupTarget()
