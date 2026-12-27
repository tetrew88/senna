"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileReadOnlyError
    target = BytesFileTarget()
