"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderStorageEvent
    target = FolderTarget()
