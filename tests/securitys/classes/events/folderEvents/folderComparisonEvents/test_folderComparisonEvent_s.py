"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderComparisonEvent
    target = FolderTarget()
