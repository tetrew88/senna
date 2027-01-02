"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupDiffChecked
    target = BackupTarget()
