"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedRemoveBackupTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveBackupTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveBackupTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveBackupTag
    target = BackupTarget()
