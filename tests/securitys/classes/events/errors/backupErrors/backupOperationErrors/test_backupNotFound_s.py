"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.backupNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupNotFound
    target = BackupTarget()
