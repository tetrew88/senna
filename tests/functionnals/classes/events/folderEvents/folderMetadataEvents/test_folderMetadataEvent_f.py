"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderMetadataEvent
    target = FolderTarget()
