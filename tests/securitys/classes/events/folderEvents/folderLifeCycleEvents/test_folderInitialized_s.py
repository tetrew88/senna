"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderInitialized
    target = FolderTarget()
