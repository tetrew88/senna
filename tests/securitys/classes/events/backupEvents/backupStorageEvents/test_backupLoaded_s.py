"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupLoaded
    target = BackupTarget()
