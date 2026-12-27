"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileAccessDenied
    target = BytesFileTarget()
