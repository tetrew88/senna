"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderInitialized
    target = FolderTarget()
