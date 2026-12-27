"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileCloned
    target = FileTarget()
