"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileDisabled
    target = FileTarget()
