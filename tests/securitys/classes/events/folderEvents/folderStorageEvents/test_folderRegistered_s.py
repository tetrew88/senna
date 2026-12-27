"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderRegistered
    target = FolderTarget()
