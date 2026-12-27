"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderTagsEvent
    target = FolderTarget()
