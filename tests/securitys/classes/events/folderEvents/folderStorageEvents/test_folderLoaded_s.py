"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderLoaded
    target = FolderTarget()
