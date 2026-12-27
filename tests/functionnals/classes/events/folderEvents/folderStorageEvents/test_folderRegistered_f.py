"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderRegistered
    target = FolderTarget()
