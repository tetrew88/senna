"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTagRemoved
    target = BackupTarget()
