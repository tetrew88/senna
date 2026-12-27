"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderActiveError
    target = FolderTarget()
