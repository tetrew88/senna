"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderStorageEvent
    target = FolderTarget()
