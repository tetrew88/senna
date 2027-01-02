"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackup
    target = BackupTarget()
