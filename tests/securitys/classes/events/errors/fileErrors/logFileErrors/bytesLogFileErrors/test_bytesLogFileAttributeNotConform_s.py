"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileAttributeNotConform
    target = BytesLogFileTarget()
