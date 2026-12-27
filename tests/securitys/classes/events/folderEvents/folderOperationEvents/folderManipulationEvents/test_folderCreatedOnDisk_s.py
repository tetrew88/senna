"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCreatedOnDisk import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderCreatedOnDisk_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderCreatedOnDisk

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderCreatedOnDisk
    target = FolderTarget()
