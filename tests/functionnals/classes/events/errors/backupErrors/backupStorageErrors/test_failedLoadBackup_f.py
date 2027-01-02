"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.failedLoadBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadBackup
    target = BackupTarget()
