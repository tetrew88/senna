"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileChecksumComputed
    target = FileTarget()
