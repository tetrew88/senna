"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderStateEvent
    target = FolderTarget()
