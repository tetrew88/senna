"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileChecksumVerified
    target = FileTarget()
