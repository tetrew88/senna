"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupLifeCycleEvent
    target = BackupTarget()
