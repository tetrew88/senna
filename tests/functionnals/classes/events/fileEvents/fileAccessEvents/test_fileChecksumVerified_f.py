"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileChecksumVerified
    target = FileTarget()
