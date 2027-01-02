"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupDisabled
    target = BackupTarget()
