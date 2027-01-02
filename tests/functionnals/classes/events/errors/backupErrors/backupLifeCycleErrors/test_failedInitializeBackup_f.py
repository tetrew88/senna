"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedInitializeBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeBackup
    target = BackupTarget()
