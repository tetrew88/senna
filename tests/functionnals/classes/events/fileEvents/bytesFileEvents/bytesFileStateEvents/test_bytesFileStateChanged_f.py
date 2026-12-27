"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileStateChanged
    target = BytesFileTarget()
