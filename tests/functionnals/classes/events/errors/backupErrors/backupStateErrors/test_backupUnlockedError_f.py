"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupStateErrors.backupUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupUnlockedError
    target = BackupTarget()
