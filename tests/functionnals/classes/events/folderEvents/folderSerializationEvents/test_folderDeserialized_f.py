"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderDeserialized
    target = FolderTarget()
