"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupUnlocked
    target = BackupTarget()
