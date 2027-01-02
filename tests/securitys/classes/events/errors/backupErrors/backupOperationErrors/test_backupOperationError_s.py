"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.backupOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupOperationError
    target = BackupTarget()
