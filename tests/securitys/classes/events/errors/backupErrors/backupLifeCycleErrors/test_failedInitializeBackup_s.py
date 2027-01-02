"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedInitializeBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeBackup
    target = BackupTarget()
