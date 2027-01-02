"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupSaved
    target = BackupTarget()
