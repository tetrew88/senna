"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.backupSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupSerializationError
    target = BackupTarget()
