"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderUnregistered
    target = FolderTarget()
