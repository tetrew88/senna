"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderComparisonEvent
    target = FolderTarget()
