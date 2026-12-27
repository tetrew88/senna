"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderOperationEvent
    target = FolderTarget()
