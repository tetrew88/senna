"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupEvent
    target = BackupTarget()
