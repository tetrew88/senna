"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderOperationEvent
    target = FolderTarget()
