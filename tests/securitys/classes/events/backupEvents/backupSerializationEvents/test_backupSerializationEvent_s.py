"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupSerializationEvent
    target = BackupTarget()
