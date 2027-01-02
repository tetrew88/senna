"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupMetadataErrors.failedUpdateBackupIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackupIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackupIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackupIdentity
    target = BackupTarget()
