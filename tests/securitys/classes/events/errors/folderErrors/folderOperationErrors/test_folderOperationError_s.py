"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderOperationError
    target = FolderTarget()
