"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderMetadataEvent
    target = FolderTarget()
