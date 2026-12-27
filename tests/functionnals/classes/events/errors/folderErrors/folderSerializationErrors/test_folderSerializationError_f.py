"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderSerializationErrors.folderSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderSerializationError
    target = FolderTarget()
