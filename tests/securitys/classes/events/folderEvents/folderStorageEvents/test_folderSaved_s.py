"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderSaved
    target = FolderTarget()
