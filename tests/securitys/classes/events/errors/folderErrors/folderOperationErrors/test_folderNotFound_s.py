"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderNotFound
    target = FolderTarget()
