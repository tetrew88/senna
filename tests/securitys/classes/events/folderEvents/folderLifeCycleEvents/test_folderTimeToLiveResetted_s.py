"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTimeToLiveResetted
    target = FolderTarget()
