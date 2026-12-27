"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCreateFolderOnDisk import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateFolderOnDisk_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateFolderOnDisk

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateFolderOnDisk
    target = FolderTarget()
