"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupExpired
    target = BackupTarget()
