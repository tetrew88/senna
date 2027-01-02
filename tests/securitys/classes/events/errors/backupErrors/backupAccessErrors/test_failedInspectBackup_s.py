"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.failedInspectBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectBackup
    target = BackupTarget()
