"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderLifeCycleEvent
    target = FolderTarget()
