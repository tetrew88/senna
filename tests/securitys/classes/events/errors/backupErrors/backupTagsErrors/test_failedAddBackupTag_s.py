"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedAddBackupTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddBackupTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddBackupTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddBackupTag
    target = BackupTarget()
