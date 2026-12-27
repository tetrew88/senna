"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderStateEvent
    target = FolderTarget()
