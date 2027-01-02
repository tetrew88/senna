"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupLockedError
    target = BackupTarget()
