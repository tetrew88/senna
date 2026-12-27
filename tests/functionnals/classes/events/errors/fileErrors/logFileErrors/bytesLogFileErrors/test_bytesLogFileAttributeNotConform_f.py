"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileAttributeNotConform
    target = BytesLogFileTarget()
