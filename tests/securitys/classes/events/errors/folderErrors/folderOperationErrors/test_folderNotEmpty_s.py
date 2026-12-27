"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderNotEmpty import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderNotEmpty_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderNotEmpty

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderNotEmpty
    target = FolderTarget()
