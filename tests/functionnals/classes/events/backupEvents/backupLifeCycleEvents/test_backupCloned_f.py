"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupCloned
    target = BackupTarget()
