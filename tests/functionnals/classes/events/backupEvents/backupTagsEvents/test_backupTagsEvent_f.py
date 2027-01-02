"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTagsEvent
    target = BackupTarget()
