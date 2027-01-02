"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupInspected
    target = BackupTarget()
