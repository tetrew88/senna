"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedUpdateBackupTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackupTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackupTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackupTags
    target = BackupTarget()
