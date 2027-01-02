"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupLocked
    target = BackupTarget()
