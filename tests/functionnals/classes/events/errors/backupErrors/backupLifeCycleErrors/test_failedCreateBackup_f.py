"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedCreateBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateBackup
    target = BackupTarget()
