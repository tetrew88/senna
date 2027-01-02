"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackupSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackupSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackupSourceName
    target = BackupTarget()
