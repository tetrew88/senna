"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderStateError
    target = FolderTarget()
