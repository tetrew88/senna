"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderAlreadyExists
    target = FolderTarget()
