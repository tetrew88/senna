"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackupIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackupIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackupIdentity
    target = BackupTarget()
