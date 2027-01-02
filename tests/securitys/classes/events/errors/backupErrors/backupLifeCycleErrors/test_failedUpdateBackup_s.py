"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBackup
    target = BackupTarget()
