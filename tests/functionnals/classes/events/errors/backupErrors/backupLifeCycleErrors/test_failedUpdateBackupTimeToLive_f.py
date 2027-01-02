"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackupTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBackupTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBackupTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBackupTimeToLive
    target = BackupTarget()
