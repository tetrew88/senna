"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStorageErrors.backupStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupStorageError
    target = BackupTarget()
