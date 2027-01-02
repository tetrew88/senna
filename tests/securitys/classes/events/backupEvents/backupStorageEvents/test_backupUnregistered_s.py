"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupUnregistered
    target = BackupTarget()
