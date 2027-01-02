"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedDisableBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableBackup
    target = BackupTarget()
