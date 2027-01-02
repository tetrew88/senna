"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.failedSerializeBackup import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeBackup_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeBackup

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeBackup
    target = BackupTarget()
