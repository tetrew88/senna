"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderError
    target = FolderTarget()
