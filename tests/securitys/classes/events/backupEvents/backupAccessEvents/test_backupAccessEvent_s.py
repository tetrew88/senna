"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupAccessEvent
    target = BackupTarget()
