"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderUpdated
    target = FolderTarget()
