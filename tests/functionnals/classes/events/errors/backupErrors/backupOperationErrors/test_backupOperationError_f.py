"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupOperationErrors.backupOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupOperationError
    target = BackupTarget()
