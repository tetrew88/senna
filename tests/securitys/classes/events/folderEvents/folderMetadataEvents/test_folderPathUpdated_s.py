"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderPathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderPathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderPathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderPathUpdated
    target = FolderTarget()
