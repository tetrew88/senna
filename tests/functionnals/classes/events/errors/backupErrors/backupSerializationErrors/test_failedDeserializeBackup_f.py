"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.failedDeserializeBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeBackup
    target = BackupTarget()
