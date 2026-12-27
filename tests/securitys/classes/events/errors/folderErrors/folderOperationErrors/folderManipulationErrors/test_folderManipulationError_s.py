"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.folderManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderManipulationError
    target = FolderTarget()
