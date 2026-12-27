"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderUnregistered
    target = FolderTarget()
