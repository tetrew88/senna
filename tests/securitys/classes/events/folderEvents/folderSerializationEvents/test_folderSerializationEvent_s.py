"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderSerializationEvent
    target = FolderTarget()
