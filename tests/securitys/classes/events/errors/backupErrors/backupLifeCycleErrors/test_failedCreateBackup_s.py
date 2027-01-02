"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedCreateBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateBackup
    target = BackupTarget()
