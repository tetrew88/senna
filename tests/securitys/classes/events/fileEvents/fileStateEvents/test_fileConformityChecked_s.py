"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileConformityChecked
    target = FileTarget()
