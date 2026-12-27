"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderExpired
    target = FolderTarget()
