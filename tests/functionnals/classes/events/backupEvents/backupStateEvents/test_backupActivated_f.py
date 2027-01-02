"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupActivated
    target = BackupTarget()
