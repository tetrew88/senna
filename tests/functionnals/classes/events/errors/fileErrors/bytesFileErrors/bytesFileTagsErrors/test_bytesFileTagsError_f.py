"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.bytesFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTagsError
    target = BytesFileTarget()
