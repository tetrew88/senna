"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderEvent
    target = FolderTarget()
