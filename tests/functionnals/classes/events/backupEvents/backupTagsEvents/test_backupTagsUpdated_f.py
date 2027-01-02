"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTagsUpdated
    target = BackupTarget()
