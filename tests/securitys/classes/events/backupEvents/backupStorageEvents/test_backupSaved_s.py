"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupSaved
    target = BackupTarget()
