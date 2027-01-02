"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.failedSerializeBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeBackup
    target = BackupTarget()
