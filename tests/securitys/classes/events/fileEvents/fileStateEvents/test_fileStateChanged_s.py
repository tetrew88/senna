"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileStateChanged
    target = FileTarget()
