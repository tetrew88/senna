"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderSerialized
    target = FolderTarget()
