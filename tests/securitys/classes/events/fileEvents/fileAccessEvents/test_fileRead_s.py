"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileRead
    target = FileTarget()
