"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderProtected import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderProtected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderProtected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderProtected
    target = FolderTarget()
