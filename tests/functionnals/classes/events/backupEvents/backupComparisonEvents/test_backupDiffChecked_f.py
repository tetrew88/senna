"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupDiffChecked
    target = BackupTarget()
