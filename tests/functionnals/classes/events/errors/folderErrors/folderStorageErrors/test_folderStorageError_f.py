"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.folderStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderStorageError
    target = FolderTarget()
