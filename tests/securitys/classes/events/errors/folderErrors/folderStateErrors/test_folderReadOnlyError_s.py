"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderReadOnlyError
    target = FolderTarget()
