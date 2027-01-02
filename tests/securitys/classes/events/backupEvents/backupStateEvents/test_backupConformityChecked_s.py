"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupConformityChecked
    target = BackupTarget()
