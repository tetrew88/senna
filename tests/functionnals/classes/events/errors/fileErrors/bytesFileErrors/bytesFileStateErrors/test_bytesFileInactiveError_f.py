"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileInactiveError
    target = BytesFileTarget()
