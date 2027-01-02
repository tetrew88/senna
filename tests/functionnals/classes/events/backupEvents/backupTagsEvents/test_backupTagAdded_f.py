"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTagAdded
    target = BackupTarget()
