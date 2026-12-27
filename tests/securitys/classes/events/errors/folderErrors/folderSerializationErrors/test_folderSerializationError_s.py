"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.folderSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderSerializationError
    target = FolderTarget()
