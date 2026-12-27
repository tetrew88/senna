"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileInspected
    target = BytesFileTarget()
