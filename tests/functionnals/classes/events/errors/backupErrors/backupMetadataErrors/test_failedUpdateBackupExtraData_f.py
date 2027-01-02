"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackupExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackupExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackupExtraData
    target = BackupTarget()
