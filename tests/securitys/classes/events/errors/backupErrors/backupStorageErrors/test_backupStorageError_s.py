"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.backupStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupStorageError
    target = BackupTarget()
