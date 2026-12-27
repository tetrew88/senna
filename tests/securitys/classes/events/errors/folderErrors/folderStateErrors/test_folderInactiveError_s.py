"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderInactiveError
    target = FolderTarget()
