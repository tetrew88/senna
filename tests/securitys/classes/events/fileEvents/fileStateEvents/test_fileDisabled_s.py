"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileDisabled
    target = FileTarget()
