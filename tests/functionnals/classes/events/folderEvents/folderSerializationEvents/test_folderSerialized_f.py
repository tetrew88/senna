"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderSerialized
    target = FolderTarget()
