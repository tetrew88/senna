"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileLocked
    target = BytesFileTarget()
