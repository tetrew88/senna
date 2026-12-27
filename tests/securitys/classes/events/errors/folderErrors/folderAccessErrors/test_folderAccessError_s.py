"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderAccessError
    target = FolderTarget()
