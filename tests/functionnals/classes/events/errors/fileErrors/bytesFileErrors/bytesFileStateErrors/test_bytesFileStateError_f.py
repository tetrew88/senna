"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileStateError
    target = BytesFileTarget()
