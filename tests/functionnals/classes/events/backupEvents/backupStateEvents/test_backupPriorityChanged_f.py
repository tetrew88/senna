"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupPriorityChanged
    target = BackupTarget()
