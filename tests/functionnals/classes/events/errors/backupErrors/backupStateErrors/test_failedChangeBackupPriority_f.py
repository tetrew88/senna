"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.failedChangeBackupPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBackupPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBackupPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBackupPriority
    target = BackupTarget()
