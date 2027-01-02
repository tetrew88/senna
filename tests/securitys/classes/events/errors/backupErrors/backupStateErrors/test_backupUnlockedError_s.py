"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupUnlockedError
    target = BackupTarget()
