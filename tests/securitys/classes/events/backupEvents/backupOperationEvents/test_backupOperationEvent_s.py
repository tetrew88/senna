"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupOperationEvent
    target = BackupTarget()
