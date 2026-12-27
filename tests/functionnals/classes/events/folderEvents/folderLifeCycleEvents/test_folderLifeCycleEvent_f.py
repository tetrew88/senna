"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderLifeCycleEvent
    target = FolderTarget()
