"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_folderExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FolderExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FolderExpired
    target = FolderTarget()
