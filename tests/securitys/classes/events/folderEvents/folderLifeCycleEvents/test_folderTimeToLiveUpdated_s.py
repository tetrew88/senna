"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderTimeToLiveUpdated
    target = FolderTarget()
