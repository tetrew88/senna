"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedCloneBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneBackup
    target = BackupTarget()
