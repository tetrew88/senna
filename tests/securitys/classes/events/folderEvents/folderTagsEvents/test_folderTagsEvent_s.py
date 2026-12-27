"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTagsEvent
    target = FolderTarget()
