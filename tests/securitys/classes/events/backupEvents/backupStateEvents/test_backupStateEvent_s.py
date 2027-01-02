"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupStateEvent
    target = BackupTarget()
