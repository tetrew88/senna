"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.folderManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderManipulationError
    target = FolderTarget()
