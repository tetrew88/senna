"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderEvent
    target = FolderTarget()
