"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderDeserialized
    target = FolderTarget()
