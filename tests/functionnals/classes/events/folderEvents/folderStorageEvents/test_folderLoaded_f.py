"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderLoaded
    target = FolderTarget()
