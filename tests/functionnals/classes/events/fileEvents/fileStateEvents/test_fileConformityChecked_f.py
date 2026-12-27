"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileConformityChecked
    target = FileTarget()
