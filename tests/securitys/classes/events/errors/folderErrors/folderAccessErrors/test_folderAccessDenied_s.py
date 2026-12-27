"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderAccessDenied
    target = FolderTarget()
