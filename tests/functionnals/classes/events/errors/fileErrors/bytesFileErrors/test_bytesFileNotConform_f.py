"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileNotConform
    target = BytesFileTarget()
