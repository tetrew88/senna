"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modFilesChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_modFilesChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModFilesChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModFilesChanged
    target = ModTarget()
