"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.failedInspectBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectBackup
    target = BackupTarget()
