"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupTagsErrors.failedAddBackupTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddBackupTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddBackupTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddBackupTag
    target = BackupTarget()
