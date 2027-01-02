"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.failedDeserializeBackup import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeBackup_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeBackup

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeBackup
    target = BackupTarget()
