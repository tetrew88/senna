"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupUnlocked
    target = BackupTarget()
