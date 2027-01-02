"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedActivateBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateBackup
    target = BackupTarget()
