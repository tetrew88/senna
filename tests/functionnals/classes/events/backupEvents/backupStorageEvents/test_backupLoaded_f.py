"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupLoaded
    target = BackupTarget()
