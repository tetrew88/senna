"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupStateChanged
    target = BackupTarget()
