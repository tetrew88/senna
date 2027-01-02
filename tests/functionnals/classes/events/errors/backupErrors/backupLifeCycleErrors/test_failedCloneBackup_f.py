"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedCloneBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneBackup
    target = BackupTarget()
