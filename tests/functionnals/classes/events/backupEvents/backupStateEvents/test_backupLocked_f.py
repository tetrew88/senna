"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupLocked
    target = BackupTarget()
