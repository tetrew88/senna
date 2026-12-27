"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderAccessEvent
    target = FolderTarget()
