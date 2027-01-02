"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackupDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackupDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackupDescription
    target = BackupTarget()
