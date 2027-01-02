"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupOperationEvent
    target = BackupTarget()
