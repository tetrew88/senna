"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.folderInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderInformationError
    target = FolderTarget()
