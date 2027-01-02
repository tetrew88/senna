"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupLifeCycleErrors.backupExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupExpiredError
    target = BackupTarget()
