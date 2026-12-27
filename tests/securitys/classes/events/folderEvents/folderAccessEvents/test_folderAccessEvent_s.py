"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderAccessEvent
    target = FolderTarget()
