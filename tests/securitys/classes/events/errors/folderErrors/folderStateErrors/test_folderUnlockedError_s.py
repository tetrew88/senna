"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderUnlockedError
    target = FolderTarget()
